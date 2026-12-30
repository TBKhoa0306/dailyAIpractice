
class HouseDataset:
    #Khởi tạo Object
    def __init__(self, areas : list[float], prices : list[float], dataset_name: str):
        self.areas = areas
        self.prices = prices
        self.dataset_name = dataset_name
        self.sample_cnt = len(self.areas)
    
    #Kiểm tra dữ liệu có hợp lệ không 
    def validate_data(self):

        if len(self.areas) == 0 or len(self.prices) == 0:
            return False

        if len(self.areas) != len(self.prices):
            return False

        for area in self.areas:
            if area <= 0:
                return False

        for price in self.prices:
            if price < 0:
                return False

        return True    

    #Hàm lấy số lượng mẫu dữ liệu
    def __len__(self):
        return len(self.areas)

    #Truy xuất một mẫu dữ liệu
    def __getitem__(self, index):
        return self.areas[index], self.prices[index]

    #Biểu diễn Object dưới dạng chuỗi
    def __str__(self):
        return f"Dataset: {self.dataset_name}\nNumber of samples: {self.sample_cnt}"

    #Lấy toàn bộ dữ liệu
    def get_data(self):
        return (self.areas, self.prices)

from math import ceil
class DataProcessor:
    #Khởi tạo bộ xử lý dữ liệu
    def __init__(self, dataset: HouseDataset, test_size: float):
        self.dataset = dataset
        self.test_size = test_size

    #Kiểm tra tính hợp lệ của dữ liệu đầu vào và test_size
    def validate_input(self):
        if self.dataset.validate_data() == False:
            return False
        
        if self.test_size <= 0 or self.test_size >= 1:
            return False
        
        return True

    #Chuẩn hóa dữ liệu diện tích theo Min-Max về khoảng [0, 1]
    def normalize(self):
        x_min = min(self.dataset.areas)
        x_max = max(self.dataset.areas)

        if x_min == x_max:
            raise ValueError("Min value and Max value not be the same")

        self.normalized_areas = []

        for area in self.dataset.areas:
            x_norm = round((area - x_min) / (x_max - x_min), 2)
            self.normalized_areas.append(x_norm)

        return self.normalized_areas  

    #Chia dữ liệu đã chuẩn hóa thành tập train và tập test
    def split_data(self):
        sum_of_samples = len(self.dataset.areas)
        number_of_testing = ceil(sum_of_samples * self.test_size)
        number_of_training = sum_of_samples - number_of_testing

        if number_of_training < 1 or number_of_testing < 1:
            raise ValueError("Not enough samples to split the dataset")

        # x : area ; y : price
        # Using slicing to take samples base on test_size
        self.x_train = self.normalized_areas[0 : number_of_training]
        self.x_test = self.normalized_areas[number_of_training : sum_of_samples]
        self.y_train = self.dataset.prices[0 : number_of_training]
        self.y_test = self.dataset.prices[number_of_training : sum_of_samples]

        return self.x_train, self.x_test, self.y_train, self.y_test

    #Thực hiện kiểm tra, chuẩn hóa, chia dữ liệu và trả về kết quả đã xử lý
    def get_processed_data(self):
        if self.validate_input() == False:
            return None
        
        self.normalize()
        self.split_data()

        self.processed_data = {
            "x_train" : self.x_train,
            "x_test" : self.x_test,
            "y_train" : self.y_train,
            "y_test" : self.y_test,
            "normalized_areas" : self.normalized_areas,
        }

        return self.processed_data

from abc import ABC, abstractmethod
class BaseModel(ABC):
    model_count = 0

    #Khởi tạo mô hình cơ sở và tăng bộ đếm số lượng mô hình
    def __init__(self, model_name: str):
        self.model_name = model_name
        self.is_trained = False
        BaseModel.model_count += 1

    #Phương thức trừu tượng để huấn luyện mô hình
    @abstractmethod
    def train(self, x_train, y_train):
        pass

    #Phương thức trừu tượng để dự đoán giá trị đầu ra
    @abstractmethod
    def predict(self, x ):
        pass

    #Lấy thông tin trạng thái của mô hình
    def get_model_info(self):
        return {
            "model_name" : self.model_name,
            "is_trained" : self.is_trained,
            "model_count" : BaseModel.model_count
        }

    #Đặt lại trạng thái chưa huấn luyện cho mô hình
    def reset(self):
        self.is_trained = False

    #Lấy tổng số lượng mô hình đã được tạo
    @classmethod
    def get_model_count(cls):
        return cls.model_count
        
class LinearRegressionModel(BaseModel):
    #Khởi tạo mô hình hồi quy tuyến tính với slope và intercept
    def __init__(self, model_name: str):
        super().__init__(model_name)
        self.slope = 0
        self.intercept = 0

    #Huấn luyện mô hình để tìm hệ số góc (slope) và hệ số chặn (intercept)
    def train(self, x_train, y_train):
        if not len(y_train):
            raise ValueError("The training data can not empty")

        if len(y_train) != len(x_train):
            raise ValueError("The size of them must be similar")
        
        n = len(y_train)

        avg_value_areas = sum(x_train) / n
        avg_value_prices = sum(y_train) / n

        numerator = 0
        denominator = 0

        for i in range(n):
            x_i = x_train[i]
            y_i = y_train[i]
            numerator += (x_i - avg_value_areas) * (y_i - avg_value_prices)
            denominator += (x_i - avg_value_areas) * (x_i - avg_value_areas)

        if denominator == 0:
            raise ZeroDivisionError("The denominator can not be zero")

        self.slope = numerator / denominator   
        self.intercept = avg_value_prices - self.slope * avg_value_areas
        self.is_trained = True

    #Dự đoán giá nhà dựa trên diện tích đầu vào x
    def predict(self, x):
        if not self.is_trained:
            raise ValueError("Model has not been trained yet")

        self.predicted_value = self.slope * x + self.intercept
        return self.predicted_value

    #Lấy bộ tham số (slope, intercept) của mô hình đã huấn luyện
    def get_parameters(self):
        if not self.is_trained:
            raise ValueError("Model has not been trained yet")
        return (round(self.slope, 2),round(self.intercept, 2))

    #Cho phép gọi trực tiếp đối tượng như một hàm để dự đoán
    def __call__(self, x):
        return self.predict(x)

class AveragePriceModel(BaseModel):
    #Khởi tạo mô hình dự đoán theo giá trung bình
    def __init__(self, model_name: str):
        super().__init__(model_name)
        self.average_price = 0

    #Huấn luyện mô hình bằng cách tính giá trung bình của tập train
    def train(self, x_train, y_train):
        if not len(y_train):
            raise ValueError("The training data can not empty")

        avg_price = sum(y_train) / len(y_train)
        self.average_price = avg_price
        self.is_trained = True

    #Dự đoán giá nhà bằng giá trung bình đã học
    def predict(self, x):
        if not self.is_trained:
            raise ValueError("Model has not been trained yet")
        return self.average_price

    #Lấy thông tin mô hình kèm theo giá trị giá trung bình
    def get_model_info(self):
        info = super().get_model_info()
        info["average_price"] = self.average_price
        return info

class ModelEvaluator:
    #Khởi tạo bộ đánh giá mô hình với giá trị thực tế và giá trị dự đoán
    def __init__(self, actual_values: list[float], predicted_values: list[float]):
        self.actual_values = actual_values
        self.predicted_values = predicted_values
        self.mae = None
        self.mse = None
    
    #Tính sai số tuyệt đối trung bình (MAE)
    def calculate_mae(self):
        if len(self.actual_values) != len(self.predicted_values):
            raise ValueError("The size of them must be similar")

        if len(self.actual_values) == 0 or len(self.predicted_values) == 0:
            raise ValueError("The data can not be empty")
        
        sum_of_errors = 0

        for i in range(len(self.actual_values)):
            sum_of_errors += abs(self.actual_values[i] - self.predicted_values[i])

        self.mae = sum_of_errors / len(self.actual_values) 
        return round(self.mae, 2)

    #Tính sai số bình phương trung bình (MSE)
    def calculate_mse(self):
        if len(self.actual_values) != len(self.predicted_values):
            raise ValueError("The size of them must be similar")

        if len(self.actual_values) == 0 or len(self.predicted_values) == 0:
            raise ValueError("The data can not be empty")
        
        sum_of_errors = 0

        for i in range(len(self.actual_values)):
            sum_of_errors += (self.actual_values[i] - self.predicted_values[i]) * (self.actual_values[i] - self.predicted_values[i]) 

        self.mse = sum_of_errors / len(self.actual_values)
        return round(self.mse,2)

    #Tính MAE, MSE và trả về báo cáo đánh giá
    def get_evaluation_report(self):

        self.calculate_mae()
        self.calculate_mse()
        return {
            "MAE" : round(self.mae, 2),
            "MSE" : round(self.mse, 2)
        }

class AITrainer:
    #Khởi tạo trình quản lý quy trình huấn luyện và đánh giá AI
    def __init__(self, dataset: HouseDataset, model: BaseModel, processor: DataProcessor, evaluator: ModelEvaluator):
        self.dataset = dataset
        self.model = model
        self.processor = processor
        self.evaluator = evaluator
        self.training_history = []

    #Chuẩn bị và kiểm tra dữ liệu đã xử lý cho quá trình huấn luyện
    def prepare_data(self):
        processed_data = self.processor.get_processed_data()
        if processed_data is None:
            raise ValueError("Failed to prepare dataset")
        else: 
            return processed_data   
        
    #Huấn luyện mô hình trên tập dữ liệu train
    def train_model(self):
        processed_data = self.prepare_data()
        x_train = processed_data["x_train"]
        y_train = processed_data["y_train"]
        self.model.train(x_train, y_train)
        
        self.training_history.append({
            "run": len(self.training_history) + 1,
            "model_name": self.model.model_name,
            "train_samples": len(x_train),
            "is_trained": self.model.is_trained,
        })

    #Đánh giá mô hình trên tập dữ liệu test và trả về báo cáo
    def evaluate_model(self):
        processed_data = self.prepare_data()
        x_test = processed_data["x_test"]
        y_test = processed_data["y_test"] 

        predicted_values = [self.model.predict(x) for x in x_test]
        
        self.evaluator.actual_values = y_test
        self.evaluator.predicted_values = predicted_values
        report = self.evaluator.get_evaluation_report()
        
        return report

    #Dự đoán giá trị mới bằng mô hình đã huấn luyện
    def predict(self, x):
        if not self.model.is_trained:
            raise ValueError("The model has not been trained yet")
        
        predicted_value = self.model.predict(x)

        return round(predicted_value, 2)

    #Tổng hợp thông tin mô hình, kết quả đánh giá và lịch sử huấn luyện
    def get_training_report(self):
        info = self.model.get_model_info()
        result_evaluation = self.evaluate_model()
        history_training = self.training_history

        return {
            "info_model" : info,
            "result_evaluation" : result_evaluation,
            "history_training" : history_training
        }




#INPUT:

# ==========================================
# 1. CREATE DATASET
# ==========================================

areas = [50, 60, 70, 80, 90, 100, 110, 120]

prices = [150, 180, 200, 230, 260, 290, 310, 350]

dataset = HouseDataset(
    areas=areas,
    prices=prices,
    dataset_name="House Price Dataset"
)


# ==========================================
# 2. CREATE DATA PROCESSOR
# ==========================================

processor = DataProcessor(
    dataset=dataset,
    test_size=0.25
)


# ==========================================
# 3. CREATE MODEL
# ==========================================

model = LinearRegressionModel(
    model_name="Linear Regression"
)


# ==========================================
# 4. CREATE EVALUATOR
# ==========================================

evaluator = ModelEvaluator(
    actual_values=[],
    predicted_values=[]
)


# ==========================================
# 5. CREATE AI TRAINER
# ==========================================

trainer = AITrainer(
    dataset=dataset,
    model=model,
    processor=processor,
    evaluator=evaluator
)


# ==========================================
# 6. TEST DATASET
# ==========================================

print("========== DATASET INFORMATION ==========")
print(dataset)
print("Valid dataset:", dataset.validate_data())


# ==========================================
# 7. TEST DATA PROCESSING
# ==========================================

print("\n========== PROCESSED DATA ==========")

processed_data = trainer.prepare_data()

for key, value in processed_data.items():
    print(f"{key}: {value}")


# ==========================================
# 8. TEST MODEL TRAINING
# ==========================================

print("\n========== MODEL TRAINING ==========")

trainer.train_model()

print("Model trained:", model.is_trained)
print("Model parameters:", model.get_parameters())


# ==========================================
# 9. TEST MODEL EVALUATION
# ==========================================

print("\n========== MODEL EVALUATION ==========")

evaluation_report = trainer.evaluate_model()

print("MAE:", evaluation_report["MAE"])
print("MSE:", evaluation_report["MSE"])


# ==========================================
# 10. TEST MODEL PREDICTION
# ==========================================

print("\n========== MODEL PREDICTION ==========")

# Input must be normalized because the model
# was trained using normalized areas.
new_area = 0.5

predicted_price = trainer.predict(new_area)

print("Input area (normalized):", new_area)
print("Predicted price:", predicted_price)


# ==========================================
# 11. TEST TRAINING REPORT
# ==========================================

print("\n========== TRAINING REPORT ==========")

report = trainer.get_training_report()

for key, value in report.items():
    print(f"{key}: {value}")
