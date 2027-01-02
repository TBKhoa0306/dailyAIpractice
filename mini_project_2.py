from abc import ABC, abstractmethod
from collections import Counter, deque
import csv
import json


class LibraryError(Exception):
    pass


class NotFound(LibraryError):
    pass


class ItemNotAvailable(LibraryError):
    pass


class HasOverdue(LibraryError):
    pass


class DebtTooHigh(LibraryError):
    pass


class RenewNotAllowed(LibraryError):
    pass


class ReservationError(LibraryError):
    pass


class LibraryItem(ABC):
    def __init__(self, item_id: str, title: str, copies: int):
        """Khởi tạo tài liệu thư viện và kiểm tra tính hợp lệ."""
        self._item_id = item_id
        self._title = title
        self._copies = copies
        self.validate()

    def validate(self):
        """Kiểm tra tiêu đề không rỗng và số bản >= 1."""
        if self._title == "":
            raise ValueError("Title can not be empty")

        if self._copies < 1:
            raise ValueError("Copies must be at least 1")

    @property
    def item_id(self):
        """Trả về mã tài liệu."""
        return self._item_id

    @property
    def title(self):
        """Trả về tiêu đề tài liệu."""
        return self._title

    @property
    def copies(self):
        """Trả về tổng số bản của tài liệu."""
        return self._copies

    @property
    @abstractmethod
    def loan_days(self):
        """Trả về số ngày được phép mượn tối đa."""
        pass

    @property
    @abstractmethod
    def daily_fine(self):
        """Trả về mức tiền phạt mỗi ngày trễ hạn."""
        pass

    def __str__(self):
        """Trả về chuỗi mô tả thông tin tài liệu."""
        return f"Item ID:{self._item_id} \n Title:{self._title} \n Copies:{self._copies}"


class Book(LibraryItem):
    def __init__(self, item_id: str, title: str, author: str, copies: int = 1):
        """Khởi tạo sách với thông tin tác giả."""
        super().__init__(item_id, title, copies)
        self._author = author

    @property
    def loan_days(self):
        """Số ngày mượn tối đa của sách (14 ngày)."""
        return 14

    @property
    def daily_fine(self):
        """Tiền phạt mỗi ngày trễ hạn của sách (5000)."""
        return 5000

    @property
    def author(self):
        """Trả về tên tác giả."""
        return self._author


class Magazine(LibraryItem):
    def __init__(self, item_id: str, title: str, issue: str, copies: int = 1):
        """Khởi tạo tạp chí với số phát hành."""
        super().__init__(item_id, title, copies)
        self._issue = issue

    @property
    def loan_days(self):
        """Số ngày mượn tối đa của tạp chí (7 ngày)."""
        return 7

    @property
    def daily_fine(self):
        """Tiền phạt mỗi ngày trễ hạn của tạp chí (2000)."""
        return 2000

    @property
    def issue(self):
        """Trả về số phát hành của tạp chí."""
        return self._issue


class DVD(LibraryItem):
    def __init__(self, item_id: str, title: str, minutes: int, copies: int = 1):
        """Khởi tạo đĩa DVD với thời lượng (phút)."""
        super().__init__(item_id, title, copies)
        self._minutes = minutes

    @property
    def loan_days(self):
        """Số ngày mượn tối đa của DVD (3 ngày)."""
        return 3

    @property
    def daily_fine(self):
        """Tiền phạt mỗi ngày trễ hạn của DVD (10000)."""
        return 10000

    @property
    def minutes(self):
        """Trả về thời lượng DVD (phút)."""
        return self._minutes


class Member(ABC):
    def __init__(self, member_id: str, name: str):
        """Khởi tạo thành viên thư viện với số nợ ban đầu bằng 0."""
        self._member_id = member_id
        self._name = name
        self._debt = 0

    @property
    def member_id(self):
        """Trả về mã thành viên."""
        return self._member_id

    @property
    def name(self):
        """Trả về tên thành viên."""
        return self._name

    @property
    def debt(self):
        """Trả về số tiền nợ hiện tại."""
        return self._debt

    @property
    @abstractmethod
    def max_items(self):
        """Trả về số lượng tài liệu tối đa được mượn cùng lúc."""
        pass

    @property
    @abstractmethod
    def fine_rate(self):
        """Trả về hệ số tiền phạt áp dụng cho thành viên."""
        pass

    def add_debt(self, amount: int):
        """Cộng thêm tiền phạt vào tổng nợ của thành viên."""
        self._debt += amount

    def pay(self, amount: int):
        """Thanh toán một phần hoặc toàn bộ tiền nợ hiện tại."""
        if amount > self._debt or amount <= 0:
            raise ValueError("Invalid payment amount")
        self._debt -= amount


class Student(Member):
    def __init__(self, member_id: str, name: str):
        """Khởi tạo thành viên sinh viên."""
        super().__init__(member_id, name)

    @property
    def max_items(self):
        """Số tài liệu tối đa sinh viên được mượn (3)."""
        return 3

    @property
    def fine_rate(self):
        """Hệ số phạt của sinh viên (1.0)."""
        return 1.0


class Teacher(Member):
    def __init__(self, member_id: str, name: str):
        """Khởi tạo thành viên giảng viên."""
        super().__init__(member_id, name)

    @property
    def max_items(self):
        """Số tài liệu tối đa giảng viên được mượn (5)."""
        return 5

    @property
    def fine_rate(self):
        """Hệ số phạt của giảng viên (0.5)."""
        return 0.5

class Loan:
    def __init__(
        self,
        member_id: str,
        item_id: str,
        borrow_day: int,
        due_day: int,
        return_day: int | None = None,
        renewed: bool = False,
    ):
        """Khởi tạo phiếu mượn tài liệu."""
        self.member_id = member_id
        self.item_id = item_id
        self.borrow_day = borrow_day
        self.due_day = due_day
        self.return_day = return_day
        self.renewed = renewed

    @property
    def is_open(self):
        """Kiểm tra phiếu mượn còn đang mở (chưa trả) hay không."""
        if self.return_day is None:
            return True
        else:
            return False

    def days_late(self, day):
        """Tính số ngày trễ hạn tính đến ngày `day` (hoặc ngày đã trả)."""
        days_late = 0
        if self.return_day is None:
            days_late = max(0, day - self.due_day)
        else:
            days_late = max(0, self.return_day - self.due_day)
        return days_late


class Library:
    def __init__(self):
        """Khởi tạo thư viện với danh sách tài liệu, thành viên, phiếu mượn và hàng đợi."""
        self._items = {}
        self._members = {}
        self._loans = []
        self._queues = {}
        self._collected = 0

    def add_item(self, item):
        """Thêm một tài liệu mới vào thư viện."""
        if item.item_id in self._items:
            raise ValueError("Item ID already exists")
        self._items[item.item_id] = item

    def add_member(self, member):
        """Đăng ký một thành viên mới vào thư viện."""
        if member.member_id in self._members:
            raise ValueError("Member ID already exists")
        self._members[member.member_id] = member

    def remove_item(self, item_id):
        """Xóa tài liệu khỏi thư viện nếu tài liệu không đang được mượn."""
        if item_id not in self._items:
            raise NotFound("Item not found")
        for loan in self._loans:
            if loan.item_id == item_id and loan.is_open == True:
                raise ValueError("The item is borrowing")
        del self._items[item_id]

    def available(self, item_id):
        """Tính số bản còn khả dụng (chưa được mượn) của tài liệu."""
        if item_id not in self._items:
            raise NotFound("Item not found")
        sum_copies = self._items[item_id].copies
        borrow_cnt = 0
        for loan in self._loans:
            if loan.item_id == item_id and loan.is_open == True:
                borrow_cnt += 1
        return sum_copies - borrow_cnt

    def search(self, keyword="", item_type=None, available_only=False):
        """Tìm kiếm tài liệu theo từ khóa, loại tài liệu và trạng thái còn sẵn."""
        result = []
        for item in self._items.values():
            if item_type != None and isinstance(item, item_type) == False:
                continue
            if available_only == True and self.available(item.item_id) == 0:
                continue
            if keyword.lower() in item.title.lower() or keyword.lower() in item.item_id.lower():
                result.append(item)
        result_sorted = sorted(result, key=lambda item: item.item_id)
        return result_sorted

    def borrow(self, member_id, item_id, day):
        """Xử lý cho thành viên mượn tài liệu và trả về ngày hết hạn."""
        if member_id not in self._members:
            raise NotFound("Member not found")
        member = self._members[member_id]

        if item_id not in self._items:
            raise NotFound("Item not found")
        item = self._items[item_id]

        if member.debt > 50000:
            raise DebtTooHigh("Member debt exceeds 50000")
        for loan in self._loans:
            if loan.member_id == member_id and loan.is_open == True and loan.days_late(day) > 0:
                raise HasOverdue("Member has overdue items")

        borrow_cnt = 0
        for loan in self._loans:
            if loan.member_id == member_id and loan.is_open:
                borrow_cnt += 1
        if borrow_cnt >= member.max_items:
            raise ValueError("Reached limit")

        for loan in self._loans:
            if loan.member_id == member_id and loan.item_id == item_id and loan.is_open:
                raise ValueError("This item is borrowed")

        if self.available(item_id) <= 0:
            raise ItemNotAvailable("Item is not available")

        if self._queues.get(item_id):
            if self._queues[item_id][0] != member_id:
                raise ItemNotAvailable("Item is reserved by another member")
            self._queues[item_id].popleft()
            if not self._queues[item_id]:
                del self._queues[item_id]

        due_day = day + item.loan_days

        new_loan = Loan(
            member_id=member_id,
            item_id=item_id,
            borrow_day=day,
            due_day=due_day
        )
        self._loans.append(new_loan)
        return due_day

    def return_item(self, member_id, item_id, day):
        """Xử lý trả tài liệu, tính tiền phạt trễ hạn (nếu có) và cộng vào nợ."""
        if member_id not in self._members:
            raise NotFound("Member not found")

        if item_id not in self._items:
            raise NotFound("Item not found")

        member = self._members[member_id]
        item = self._items[item_id]

        for loan in self._loans:
            if loan.member_id == member_id and loan.item_id == item_id and loan.is_open:
                loan.return_day = day

                days_late = loan.days_late(day)
                fine = days_late * item.daily_fine * member.fine_rate

                member.add_debt(fine)

                return fine

        raise ValueError("No active loan found")

    def renew(self, member_id, item_id, day):
        """Gia hạn thời gian mượn thêm 1 chu kỳ nếu chưa gia hạn, chưa quá hạn và không có đặt trước."""
        if member_id not in self._members or item_id not in self._items:
            raise NotFound("Member or item not found")

        item = self._items[item_id]

        for loan in self._loans:
            if loan.member_id == member_id and loan.item_id == item_id and loan.is_open:
                if loan.renewed:
                    raise RenewNotAllowed("Already renewed")

                if loan.days_late(day) > 0:
                    raise RenewNotAllowed("Item is overdue")

                if self._queues.get(item_id):
                    raise RenewNotAllowed("Item has reservations")

                loan.due_day += item.loan_days
                loan.renewed = True

                return loan.due_day

        raise RenewNotAllowed("No active loan found")

    def pay(self, member_id, amount):
        """Ghi nhận thành viên thanh toán nợ và cộng vào tổng tiền phạt đã thu."""
        if member_id not in self._members:
            raise NotFound("Member not found")

        member = self._members[member_id]
        member.pay(amount)

        self._collected += amount

    def reserve(self, member_id, item_id):
        """Đặt trước tài liệu khi hiện tại không còn bản khả dụng."""
        if member_id not in self._members or item_id not in self._items:
            raise NotFound("Member or item not found")

        if self.available(item_id) > 0:
            raise ReservationError("Item is still available")

        for loan in self._loans:
            if loan.member_id == member_id and loan.item_id == item_id and loan.is_open:
                raise ReservationError("Member already borrowed this item")

        if item_id not in self._queues:
            self._queues[item_id] = deque()

        if member_id in self._queues[item_id]:
            raise ReservationError("Already reserved")

        self._queues[item_id].append(member_id)

    def cancel_reservation(self, member_id, item_id):
        """Hủy lượt đặt trước tài liệu của thành viên trong hàng đợi."""
        if member_id not in self._members or item_id not in self._items:
            raise NotFound("Member or item not found")

        if item_id not in self._queues:
            raise ReservationError("No reservation queue")

        if member_id not in self._queues[item_id]:
            raise ReservationError("Reservation not found")

        self._queues[item_id].remove(member_id)

        if not self._queues[item_id]:
            del self._queues[item_id]

    def history(self, member_id):
        """Trả về toàn bộ lịch sử các phiếu mượn của thành viên."""
        if member_id not in self._members:
            raise NotFound("Member not found")

        return [
            loan for loan in self._loans
            if loan.member_id == member_id
        ]

    def overdue(self, day):
        """Trả về danh sách các phiếu mượn đang quá hạn tính đến ngày `day`, sắp xếp giảm dần theo số ngày trễ."""
        result = []

        for loan in self._loans:
            if loan.is_open and loan.days_late(day) > 0:
                result.append(loan)

        return sorted(
            result,
            key=lambda loan: loan.days_late(day),
            reverse=True
        )

    def top_items(self, n):
        """Trả về danh sách mã `n` tài liệu được mượn nhiều nhất."""
        borrow_counter = Counter()

        for loan in self._loans:
            borrow_counter[loan.item_id] += 1

        result = sorted(
            borrow_counter.items(),
            key=lambda x: (-x[1], x[0])
        )

        return [item_id for item_id, count in result[:n]]

    def total_fines_collected(self):
        """Trả về tổng số tiền phạt thư viện đã thu được."""
        return self._collected

#HOC PHAN NAY: 
    def save(self, path):
        """Lưu toàn bộ dữ liệu thư viện ra tệp JSON."""
        data = {
            "items": [],
            "members": [],
            "loans": [],
            "queues": {},
            "collected": self._collected
        }

        for item in self._items.values():
            item_data = {
                "item_id": item.item_id,
                "title": item.title,
                "copies": item.copies
            }

            if isinstance(item, Book):
                item_data["type"] = "Book"
                item_data["author"] = item.author

            elif isinstance(item, Magazine):
                item_data["type"] = "Magazine"
                item_data["issue"] = item.issue

            elif isinstance(item, DVD):
                item_data["type"] = "DVD"
                item_data["minutes"] = item.minutes

            data["items"].append(item_data)

        for member in self._members.values():
            member_data = {
                "member_id": member.member_id,
                "name": member.name,
                "debt": member.debt
            }

            if isinstance(member, Student):
                member_data["type"] = "Student"

            elif isinstance(member, Teacher):
                member_data["type"] = "Teacher"

            data["members"].append(member_data)

        for loan in self._loans:
            data["loans"].append({
                "member_id": loan.member_id,
                "item_id": loan.item_id,
                "borrow_day": loan.borrow_day,
                "due_day": loan.due_day,
                "return_day": loan.return_day,
                "renewed": loan.renewed
            })

        for item_id, queue in self._queues.items():
            data["queues"][item_id] = list(queue)

        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    @classmethod
    def load(cls, path):
        """Đọc dữ liệu từ tệp JSON và khôi phục lại đối tượng Library."""
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        library = cls()

        for item_data in data["items"]:
            item_type = item_data["type"]

            if item_type == "Book":
                item = Book(
                    item_data["item_id"],
                    item_data["title"],
                    item_data["author"],
                    item_data["copies"]
                )

            elif item_type == "Magazine":
                item = Magazine(
                    item_data["item_id"],
                    item_data["title"],
                    item_data["issue"],
                    item_data["copies"]
                )

            elif item_type == "DVD":
                item = DVD(
                    item_data["item_id"],
                    item_data["title"],
                    item_data["minutes"],
                    item_data["copies"]
                )

            library.add_item(item)

        for member_data in data["members"]:
            member_type = member_data["type"]

            if member_type == "Student":
                member = Student(
                    member_data["member_id"],
                    member_data["name"]
                )

            elif member_type == "Teacher":
                member = Teacher(
                    member_data["member_id"],
                    member_data["name"]
                )

            member._debt = member_data["debt"]
            library.add_member(member)

        for loan_data in data["loans"]:
            loan = Loan(
                member_id=loan_data["member_id"],
                item_id=loan_data["item_id"],
                borrow_day=loan_data["borrow_day"],
                due_day=loan_data["due_day"],
                return_day=loan_data["return_day"],
                renewed=loan_data["renewed"]
            )

            library._loans.append(loan)

        for item_id, members in data["queues"].items():
            library._queues[item_id] = deque(members)

        library._collected = data["collected"]

        return library

    def export_overdue_csv(self, path, day):
        """Xuất danh sách các phiếu mượn quá hạn tính đến ngày `day` ra tệp CSV."""
        overdue_loans = self.overdue(day)

        with open(path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)

            writer.writerow([
                "member_id",
                "item_id",
                "days_late"
            ])

            for loan in overdue_loans:
                writer.writerow([
                    loan.member_id,
                    loan.item_id,
                    loan.days_late(day)
                ])
    

#Input
def expect(error, func, *args):
    """Kiểm tra hàm `func(*args)` có ném đúng ngoại lệ `error` như mong đợi hay không."""
    try:
        func(*args)
    except error:
        return
    raise AssertionError(f"Phải ném {error.__name__}")

lib = Library()
for item in (Book("B1", "Dế Mèn", "Tô Hoài"), Book("B2", "Python", "An", 2),
             Book("B3", "Thuật toán", "Bình"), Magazine("M1", "Khoa học", 12),
             DVD("D1", "Vũ trụ", 90)):
    lib.add_item(item)
for member in (Student("S1", "Lan"), Student("S2", "Huy"), Teacher("T1", "Minh")):
    lib.add_member(member)

assert lib.borrow("S1", "B1", 1) == 15
expect(ItemNotAvailable, lib.borrow, "S2", "B1", 2)
lib.reserve("S2", "B1")
expect(ReservationError, lib.reserve, "S2", "B1")
expect(ReservationError, lib.reserve, "S1", "B1")
expect(RenewNotAllowed, lib.renew, "S1", "B1", 10)

lib.borrow("T1", "B2", 1)
assert lib.available("B2") == 1
assert lib.renew("T1", "B2", 10) == 29
expect(RenewNotAllowed, lib.renew, "T1", "B2", 11)

assert lib.return_item("S1", "B1", 18) == 15000
expect(ItemNotAvailable, lib.borrow, "T1", "B1", 18)
lib.borrow("S2", "B1", 18)

lib.borrow("S1", "D1", 18)
expect(HasOverdue, lib.borrow, "S1", "M1", 22)
assert lib.return_item("S1", "D1", 28) == 70000
expect(DebtTooHigh, lib.borrow, "S1", "M1", 28)
expect(ValueError, lib.pay, "S1", 100000)
lib.pay("S1", 40000)
lib.borrow("S1", "M1", 28)

assert lib.total_fines_collected() == 40000
assert len(lib.history("S1")) == 3
assert lib.top_items(2) == ["B1", "B2"]
found = lib.search(item_type=Book, available_only=True)
assert [i.item_id for i in found] == ["B2", "B3"]
print("Đạt tất cả kiểm thử!")