def process_data():
    # 模拟数据读取、清洗、输出
    raw_data = {"id": 1, "value": " test data "}
    cleaned = {k: v.strip() if isinstance(v, str) else v for k, v in raw_data.items()}
    print("Cleaned data:", cleaned)
