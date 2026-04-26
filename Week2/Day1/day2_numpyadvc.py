import numpy as np


# Array and scalar broadcasting
arr = np.array([1,2,3])
# print(arr + 10)

matrixA = np.array([[1,2,3], [4,5,6]])
vectorA = np.array([1,0,1])
# print(matrixA + vectorA)

# print(f"Sum: \n {np.sum(matrixA)}")
# print(f"Mean \n {np.mean(matrixA)}")
# print(f"Max: \n {np.mean(matrixA)}")
# print(f"Min: \n {np.mean(matrixA)}")
# print(f"Standard Deviation: \n {np.std(matrixA)}")
# print(f"Sum along the rows: \n {np.sum(matrixA, axis=1)}")
# print(f"Sum along the columns: \n {np.sum(matrixA, axis=0)}")


num_arr = np.array([1,2,3,4,5,6,7,8,9])
even_nums = num_arr[num_arr % 2 == 0]
# print(f"Even numbers from num_arr: \n {even_nums}")

num_arr[num_arr > 3] = 0
# print(f"New nums_arrs: \n {num_arr}")


random_matrix_array = np.random.rand(3,3)
# print(f"3 by 3 random matrix float numbers \n {random_matrix_array}")

random_matrix_int_arr = np.random.randint(0, 10, size=(2,3))
# print(f"Random 2 by 3 matrix int numbers \n {random_matrix_int_arr}")

#  setting a random set makes the output to be the same
np.random.seed(10)
random_matrix_array = np.random.rand(3,3)
# print(f"3 by 3 random matrix float numbers \n {random_matrix_array}")

random_matrix_int_arr = np.random.randint(0, 10, size=(2,3))
# print(f"Random 2 by 3 matrix int numbers \n {random_matrix_int_arr}")

# Generate and Normalize Random Float Dataset
print("\n" + "="*50)
print("NORMALIZATION EXAMPLE")
print("="*50)

# Generate random floats between -100 and 100
np.random.seed(42)
dataset = np.random.uniform(-100, 100, size=(5, 4))
print(f"Original Dataset:\n{dataset}\n")
print(f"Original - Min: {dataset.min():.2f}, Max: {dataset.max():.2f}\n")

# Normalize between 0 and 1 using min-max normalization
# Formula: (x - min) / (max - min)
min_val = dataset.min()
max_val = dataset.max()
normalized_dataset = (dataset - min_val) / (max_val - min_val)

print(f"Normalized Dataset (0-1):\n{normalized_dataset}\n")
print(f"Normalized - Min: {normalized_dataset.min():.2f}, Max: {normalized_dataset.max():.2f}\n")

# Alternative: Using sklearn (if available)
# from sklearn.preprocessing import MinMaxScaler
# scaler = MinMaxScaler()
# normalized_sklearn = scaler.fit_transform(dataset)


# Conditional Replacement - Binary Mask Creation
print("\n" + "="*50)
print("CONDITIONAL REPLACEMENT - BINARY MASK")
print("="*50)

# Create a sample dataset
np.random.seed(123)
sample_data = np.random.uniform(0, 20, size=(4, 5))
print(f"Sample Dataset:\n{sample_data}\n")

# Define threshold
threshold = 10.0
print(f"Threshold: {threshold}\n")

# Create binary mask: True for values above threshold, False otherwise
mask = sample_data > threshold
print(f"Binary Mask (values > {threshold}):\n{mask}\n")

# Convert boolean mask to integers (1 for True, 0 for False)
binary_mask = mask.astype(int)
print(f"Binary Mask as Integers:\n{binary_mask}\n")

# Conditional replacement: replace values above threshold with 1, others with 0
conditional_replacement = np.where(sample_data > threshold, 1, 0)
print(f"Conditional Replacement (1 if > {threshold}, else 0):\n{conditional_replacement}\n")

# More complex conditional replacement
complex_replacement = np.where(sample_data > 15, 2,    # High values -> 2
                              np.where(sample_data > 10, 1,  # Medium values -> 1
                                      0))  # Low values -> 0
print(f"Multi-level Conditional Replacement:\n{complex_replacement}\n")

# Count values above threshold
count_above = np.sum(mask)
print(f"Number of values above {threshold}: {count_above}")

# Percentage above threshold
percentage_above = (count_above / sample_data.size) * 100
print(f"Percentage above {threshold}: {percentage_above:.1f}%\n")

# Extract values above threshold
values_above = sample_data[mask]
print(f"Values above {threshold}: {values_above}")


# Create a sample 3D array
arr_3d = np.random.randint(0, 10, size=(2, 3, 4))

# Statistics along different axes
# print(f"Sum along axis 0: {np.sum(arr_3d, axis=0)}")           # Shape: (3, 4)
# print(f"Sum along axis 1: {np.sum(arr_3d, axis=1)}")           # Shape: (2, 4)
# print(f"Sum along axis 2: {np.sum(arr_3d, axis=2)}")           # Shape: (2, 3)

# print(f"Mean along axis 0: {np.mean(arr_3d, axis=0)}")         # Shape: (3, 4)
# print(f"Max along axis 1: {np.max(arr_3d, axis=1)}")           # Shape: (2, 4)
# print(f"Min along axis 2: {np.min(arr_3d, axis=2)}")           # Shape: (2, 3)
# print(f"Std along axis 0: {np.std(arr_3d, axis=0)}")           # Shape: (3, 4)

# Global statistics (no axis)
# print(f"Total sum: {np.sum(arr_3d)}")                          # Scalar
# print(f"Overall mean: {np.mean(arr_3d)}")                      # Scalar