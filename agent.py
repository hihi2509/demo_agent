import os 
from dotenv import load_dotenv 
from langchain.agents import create_agent 
from langchain_openai import ChatOpenAI 
load_dotenv() 
# 1. Dữ liệu sản phẩm 
PRODUCTS = { 
    "SP01": "Chuột không dây: 250.000 đồng", 
    "SP02": "Bàn phím cơ: 850.000 đồng", 
    "SP03": "Tai nghe Bluetooth: 650.000 đồng", 
    "SP04": "Sạc dự phòng: 450.000 đồng", 
    "SP05": "Cáp USB-C: 120.000 đồng" 
} 
# 2. Công cụ tra cứu giá 
def get_price(product_id: str) -> str: 
    """Tra cứu giá bán theo mã sản phẩm.""" 
    print("Đang tra cứu:", product_id) 
    return PRODUCTS.get( 
        product_id.strip().upper(), 
        "Không tìm thấy sản phẩm" 
    ) 
# 3. Khởi tạo LLM 
model = ChatOpenAI( 
    model="deepseek-flash", 
    api_key=os.environ["DEEPSEEK_API_KEY"], 
    base_url="https://api.deepseek.com", 
    use_responses_api=False, 
    extra_body={"thinking": {"type": "disabled"}} 
    ) 
# 4. Tạo AI Agent 
agent = create_agent( 
    model=model, 
    tools=[get_price], 
    system_prompt=""" 
    Bạn là nhân viên tra cứu giá sản phẩm. 
    Danh mục sản phẩm: 
    SP01: Chuột không dây 
    SP02: Bàn phím cơ 
    SP03: Tai nghe Bluetooth 
    SP04: Sạc dự phòng 
    SP05: Cáp USB-C 
    Hãy xác định mã sản phẩm từ câu hỏi. 
    Sử dụng get_price để tra cứu giá. 
    Không tự tạo giá sản phẩm. 
    Nếu không có sản phẩm, hãy thông báo. 
    Trả lời ngắn gọn bằng tiếng Việt. 
    """ 
)

# 5. Hàm tương tác với Agent 
def ask_agent(question): 
    result = agent.invoke( 
        {
            "messages": [ 
                {
                    "role": "user", 
                    "content": question
                } 
            ]
        }, 
        config={"recursion_limit": 10} 
    )

    return result["messages"][-1].content 

# 6. Chạy thử 
if __name__ == "__main__": 
    question = input("Khách hàng: ") 
    print("AI Agent:", ask_agent(question)) 