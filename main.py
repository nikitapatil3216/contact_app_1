import requests
import streamlit as st
import pandas as pd

#response = requests.get('https://jsonplaceholder.typicode.com/users')

#users = response.json()
#print(type(users))
#for user in users:
   # print(user['id'])
    #print(user['name'])
    #print(user['email'])

st.set_page_config(
      page_title="contact app project",
      page_icon="❤️"
  )
    
st.title("contact app project")
st.write("click the button to get the users data")

if st.button("fetch users data"):
    print("button clicked")
    response = requests.get('https://jsonplaceholder.typicode.com/users')
    users = response.json()
    
    users_data=[]
    for user in users:
        users_data.append({
            "id": user['id'],
            "name": user['name'],
            "email": user['email'],
            "website": user['website']
        })
        
    
    df = pd.DataFrame(users_data)
    st.subheader("contacts data")
    st.dataframe(df)