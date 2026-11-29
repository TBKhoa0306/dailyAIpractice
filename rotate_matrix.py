image = [
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160]
]

# Rotate the matrix 90 degree
matrix = image[::-1]
rotate_90 = [[matrix[i][j] for i in range(len(matrix))] for j in range(len(matrix))]

# Take the size of the origin matrix by rows and cols num
rows_num = len(rotate_90)
cols_num = len(rotate_90[0])

crop_size = 2 #crop size: crop_size * crop_size

# Crop the 2*2 matrix
matrix_2d = rotate_90[crop_size - 1 : crop_size + 1]
crop_matrix = [row[crop_size - 1 : crop_size + 1] for row in matrix_2d]

# Calculate average value of rotated matrix 
sum_of_ele = 0
for i in range(len(rotate_90)):
    for j in range(len(rotate_90)):
        sum_of_ele += rotate_90[i][j]
avg = round(sum_of_ele / (rows_num * cols_num) , 1)

# Using nested list comprehension to create list of dicts 
bright_pixels_2d = [
    [
        {"pos": (i, j), "val": rotate_90[i][j]}
        for j in range(cols_num)
        if rotate_90[i][j] > avg
    ]
    for i in range(rows_num)
]

print("Rotated 90 degree CW: ", rotate_90)
print("Center crop 2x2: ", crop_matrix)
print("Bright pixels (> 85.0): ", bright_pixels_2d)