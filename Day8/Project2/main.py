import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=""" 
    Role:Act as an experienced software tester.
    Context:AcademyBugs is an online shopping application where users can register, log in, search products, add products to cart, update quantities, remove products and checkout.
    Scenario:Verify Shopping Cart Functionality. Test adding products, updating quantities, removing products and handling an empty cart.
    Task:Generate exactly 6 test cases for this scenario. Include positive, negative and boundary test cases.
    Constraints:
    - Use simple English.
    - Start test case IDs from TC_001.
    - Use REQ_01 as the requirement ID.
    - Set actual_result as "Not executed".
    - Return only valid JSON.
    Format:
    [
    {
    "id": "TC_001",
    "scenario": "Verify adding a product to cart",
    "req_id": "REQ_01",
    "title": "Add product to cart",
    "precondition": "User is logged in",
    "test_data": "Product: Laptop, Quantity: 1",
    "steps": "Search product and click Add to Cart",
    "expected_result": "Product should be added successfully",
    "actual_result": "Not executed"
    }
    ]"""
)

print(response.text)