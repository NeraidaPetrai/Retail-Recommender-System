import kagglehub

# Download latest version
path = kagglehub.dataset_download("mashlyn/online-retail-ii-uci", output_dir="./data")

print("Path to dataset files:", path)