import streamlit as st
import app_2

st.set_page_config(page_title="My cafe")
st.title("Welcome to our cafe!")

menu = st.sidebar.selectbox(
    "Cafe menu",
    {
        "Home", 
        "All products", 
        "Search products", 
        "products by category",
        "Add products", 
        "Update products", 
        "Delete products"
    }
)

#============================================
if menu == "Home":
    
    st.header("Search our delicious menu")
    
#============================================
elif menu == "All products":
    st.header("All Products")
    
    result = app_2.get_all()
    
    if result != "Error":
        products = result["products"]
        
        for product in products:
            st.subheader(product[1])
            st.write("Price : ", product[2])
            st.write("Category : ", product[3])
            st.write("Stock : ", product[4])
            
            if product[5]:
                st.image(product[5], width=200)
            st.divider()
            
    else:
        st.error("Can not connect to API")
                    
#============================================
elif menu == "Search products":
    
    st.header("Seaarch Products")
    
    name = st.text_input("Product Name")
    if st.button("Search"):
        result = app_2.search_product(name)
        
        if result != "Error":
            products = result["products"]
            
            if products:
                for product in products:
                    st.subheader(product[1])
                    st.write("Price : ", product[2])
                    st.write("Category : ", product[3])
                    st.write("stock : ", product[4])
                    
                    if product[5]:
                        st.image(product[5], width=200)
            
            else:
                st.warning("Product not found!")
                
        else:
            st.error("API Error")
                             
#============================================               
elif menu == "products by category":
    st.header("Products by category")
    category = st.selectbox(
        "Choose category", 
        ["Coffee", "Cold drink", "None coffee", "Desert"]
    )
    
    if st.button("Show products"):
        result = app_2.get_by_category(category)
        
        if result != "Error":
            products = result["products"]
            
            if products:
                for product in products:
                    st.subheader(product[1])
                    st.write("Price : ", product[2])
                    st.write("Stock : ", product[4])
                    
                    if product[5]:
                        st.image(product[5], width=200)
                        
            else:
                st.warning("No products found!")
        else:        
            st.error("API error")
                        
#============================================
elif menu == "Add products":
    st.header("Add new products")
    
    name = st.text_input("Product name : ")
    price = st.number_input("Price : ", min_value=0.0)
    category = st.selectbox(
        "Choose category", 
        ["Coffee", "Cold drink", "None coffee", "Desert"]
    )
    
    stock = st.number_input("Stock : ", min_value=0, step=1)
    image = st.text_input("Image address : ")
    
    if st.button("Add product"):
        result = app_2.add_product(name, price, category, stock, image)
        
        if result != "Error":
            st.success("Product added successfully!")
        else:
            st.erre("Error adding product")    

#============================================
elif menu == "Update products":
    st.header("Update products")
    
    id = st.number_input("product ID : ", min_value=1, step=1)
    name = st.text_input("New name : ")
    price = st.number_input("New price : ", min_value=0, step=10000)
    category = st.selectbox(
        "Choose category", 
        ["Coffee", "Cold drink", "None coffee", "Desert"]
    )
    stock = st.number_input("New stock : ", min_value=0, step=1)
    image = st.text_input("New image address : ")
    
    if st.button("Update"):
        result = app_2.update_product(id, name, price, category, stock, image)
        
        if result != "Error":
            if result["message"] == "Product updated successfully!":
                st.success("Product updated successfully")
            else:
                st.warning("Product not found!")    
        else:
            st.error("Error updating product")    
                
#============================================
elif menu == "Delete products":
    st.header("Delete product")
    
    id = st.number_input("Product id: ", min_value=1, step=1)
    if st.button("Delete"):
        result = app_2.delete_product(id)
        
        if result != "Error":
            st.success("Product deleted successfully")
        else:
            st.error("Error deleting product")    
            