from fastapi import FastAPI, Request
from http_method_practice.moCdata import product
from http_method_practice.dtos import new_Product


app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to fastapi !"}

@app.get("/products")
def get_products():
    return product

# path parameters
@app.get("/product/{product_id}")
def get_One_product(product_id: int):
    # define a logic 
    for One_product in product:
        if One_product["Id"] == product_id:
            return One_product
    return {"message" : "Product not found !"} 
    
# query parameters
@app.get("/product")
def get_product_by_query(request: bool = None, price: int = None):
    if request:
        return {"message": "Request is True"}
    elif price:
        filtered_product = [p for p in product if p["price"] < price]
        return filtered_product
    else:
        return {"message": "No query parameters provided."}
    
    
@app.post("/new_product")
def create_product(new_product: new_Product):
    product_dict = new_product.model_dump()
    product.append(product_dict)
    
    return {"message": "Product created successfully", "product": new_product}

@app.put("/update_product/{product_id}")

def update_product(product_id: int, updated_product: new_Product):
    for index, existing_product in enumerate(product):
        if existing_product["Id"] == product_id:
            product[index] = updated_product.model_dump()
            product.append(updated_product.model_dump())
            return {"message": "Product updated successfully", "product": updated_product}
    return {"message": "Product not found"}

@app.delete("/delete_product/{product_id}")

def delete_product(product_id: int):
    for index, existing_product in enumerate(product):
        if existing_product["Id"] == product_id:
            deleted_product = product.pop(index)
            return {"message": "Product deleted successfully", "product": deleted_product}
    return {"message": "Product not found"}