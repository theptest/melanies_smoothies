# Import python packages
import streamlit as st
from snowflake.snowpark.functions import col

# Write directly to the app
st.title(f":cup_with_straw: Customize Your Smoothie! :cup_with_straw:")
st.write(
  """
  Choose the fruits you want in you costum smoothie!
  """
)

## Adding a name box
name_on_order = st.text_input("Name on Smoothie")
st.write("The name on your Smoothie will be:", name_on_order)

# Importing fruit column from datasheet
cnx = st.connection("snowflake")
session = cnx.session()
my_dataframe = session.table("smoothies.public.fruit_options").select(col('FRUIT_NAME'))
# st.dataframe(data=my_dataframe, use_container_width=True)

# Allowing for multi select
ingredients_list = st.multiselect(
    "Choose up to 5 ingredients",
    my_dataframe,
    max_selections=5
)

# Adding a display for the options. This states that if ingredients_list is not null: then do everything below this line that is indented.
# if ingredients_list:
    # st.write(ingredients_list)
    # st.text(ingredients_list)

    # for fruit_chosen in ingredients_list: #A for loop, so that for for each fruit_chosen in ingredients_list multiselect box: do everything below this line that is indented.
        # ingredients_string += fruit_chosen + ' ' # += means add this to what is already in the variable
    
    # st.write(ingredients_string) # output of the string

ingredients_string = '' # this adds an empty string, which allows for converting the list into a string.

if ingredients_list:
    for fruit_chosen in ingredients_list: 
        ingredients_string += fruit_chosen + ' '

# Insterting an SQL statement, so that values cam be put into the tables in the worksheet
my_insert_stmt = """ 
insert into smoothies.public.orders(ingredients,name_on_order) values 
('""" + ingredients_string + """', '""" + name_on_order + """')
"""
# st.write(my_insert_stmt)
# st.stop()

# Adding a submit botton
time_to_insert = st.button('Submit Order')

# Inserting the order into snowflake table via the SQL statement above
if time_to_insert:
    session.sql(my_insert_stmt).collect()
    st.success('Your Smoothie is ordered!', icon="✅")

# nutrition facts
import requests  
smoothiefroot_response = requests.get("[https://my.smoothiefroot.com/api/fruit/Watermelon](https://my.smoothiefroot.com/api/fruit/Watermelon)")  
# st.text(smoothiefroot_response.json())
sf_df = st.dataframe(data=smoothiefroot_response.json(), use_container_width=True)
