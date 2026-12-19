import requests


def get_all():
    url = "http://127.0.0.1:8000/getall"
    response = requests.get(url)

    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        return response


# 2. Get product by ID
def get_product_by_id(id):
    url = f"http://127.0.0.1:8000/get-product/{id}"
    response = requests.get(url)

    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        return response


# 3. Get products by category
def get_by_category(category):
    url = f"http://127.0.0.1:8000/get-category/{category}"
    response = requests.get(url)

    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        return response


# 4. Search product by name
def search_product(name):
    url = f"http://127.0.0.1:8000/search/{name}"
    response = requests.get(url)

    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        return response
    
    

# 5. Add new product
def add_product(name, price, category, stock, image):
    url = f"http://127.0.0.1:8000/add-product?name={name}&price={price}&category={category}&stock={stock}&image={image}"
    response = requests.post(url)

    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        return response


# 6. Update product
def update_product(id, name, price, category, stock, image):
    url = f"http://127.0.0.1:8000/update-product?id={id}&name={name}&price={price}&category={category}&stock={stock}&image={image}"
    response = requests.put(url)

    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        return response


# 7. Delete product
def delete_product(id):
    url = f"http://127.0.0.1:8000/delete-product/{id}"
    response = requests.delete(url)

    if response.status_code != 200:
        return "Error"
    else:
        response = response.json()
        return response


if __name__ == "__main__":
    #print(get_all())
    #print(get_product_by_id(1))
    #print(get_by_category("Coffee"))
    #print(search_product("Latte"))
    #print(add_product("Latte", 320000, "Coffee", 10, "https://unsplash.com/s/photos/latte"))
    #print(add_product("Chocolate cake", 250000, "Desert", 10, "https://stock.adobe.com/search?k=chocolate+cake"))
    #print(add_product("Mojito", 280000, "Cold drinks", 25, "https://www.saveur.com/article/wine-and-drink/mojito/"))
    #print(update_product(2, "Chocolate cake", 350000, "Desert", 25, "https://stock.adobe.com/search?k=chocolate+cake"))
    print(delete_product(3))
    

   