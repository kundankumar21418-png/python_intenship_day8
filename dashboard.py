st.title("streamlit app of SAGAR")
st.title("Welcome to our Dashboard")
st.header("I am Header")
st.write("You can write", 10+34)
name = st.text_input("Enter your name :")
age = st.number_input("Enter the Age ")
st.write("Your name is:",name)
st.selectbox("enter your Course: ", ["BCA" , "B.TECH" , "MCA"])
if st.button("Click ME"):
    st.success("Clicked Button")
file = st.file_uploaader("Upload your File")
if file:
    content = file.read()
st.write("File uploaded successfully")


data = {"NAME" : ["Noor","Anurag","Ashok","Sagar"], "Marks" : [10,20,30,40]}
df = pd.DataFrame(data)
st.dataframe(df)

data = pd.DataFrame({
    "Marks" : [10,20,30,40]
})
st.line_chart(data)
st.bar_chart(data)

subject = ["Python", "C++", "Java"]
marks = [2, 10, 20]