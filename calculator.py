import streamlit as st

col9,col10,= st.columns([4,1])
with col9:
    st.title("MY POKIE CALCULATOR🎀 ") 

with col10:
    st.image("data:image/jpeg;base64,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",width=100,)
   
st.markdown("**DO YOUR CALCULATION📊**",
unsafe_allow_html=True)
# st.write("DO YOUR CALCULATION📊")


st.sidebar.title("FOR CALCULATION")
choice = st.sidebar.selectbox("Choose", ["None","ADD", "SUB","MULTIPLY","DIVISION"])



a = st.number_input("Enter Your   1️⃣st Number ：",step=1)
b = st.number_input("Enter Your   2️⃣nd Number ：",step=1)

# a=st.slider("ENTER YOUR 1ST NUM",min_value = 1, max_value=10000, value =50)
# b=st.slider("ENTER YOUR 2ST NUM",min_value = 1, max_value=10000, value =50)

if choice == "ADD":
    result = a+b
    st.write(result)

col1,col2,col3,col4 = st.columns(4)

st.markdown("""
<style>
    .st-key-btn_add button {
            background-color: pink;
            color : black;
            }   

    .st-key-btn_sub button {
            background-color: pink;
            color : black;
            }   

    .st-key-btn_mul button {
            background-color: pink;
            color : black;
            }   
    .st-key-btn_divi button {
            background-color: pink;
            color : black;
            }   

    .st-key-btn_floor button {
            background-color: pink;
            color : black;
            }   

    .st-key-btn_remain button {
            background-color: pink;
            color : black;
            }   
    .st-key-btn_sq button {
            background-color: pink;
            color : black;
            }   

    .st-key-btn_sqq button {
            background-color: pink;
            color : black;
            }  
    st-key-btn_tit button {
            background-color: pink;
            color : black;
            }  
    
            </style>""",unsafe_allow_html=True)


# st.markdown("""
# <style>

# [data-testid="stAppViewContainer"] {
#     background-image: url("https://wallpapers.com/images/hd/plain-pastel-color-068tpapjuryw52vy.jpg");
#     background-size: cover;
#     background-position: center;
#     background-repeat: no-repeat;
# }

# </style>
# """, unsafe_allow_html=True)




with col1:
    
   
    if st.button("Add (✚)",key="btn_add"):
    
        

        with st.popover("Click Me",key="key1"):
        

            st.write("Result :",a+b)
            
        
with col2:
   
    if st.button("Sub (−)", key="btn_sub"):
        with st.popover("Click Me",key="key2"):
            st.write("Result :",a-b)


with col3:
    
    if st.button("Multiply (﹡)", key="btn_mul"):
        with st.popover("Click Me",key="key3"):
            st.write("Result :",a*b)

with col4:
    
    if st.button("Divison (÷)", key="btn_divi"):
        with st.popover("Click Me",key="key4"):
            st.write("Result :",a/b)


st.write("")
st.write("")


col5,col6,col7,col8= st.columns(4)

with col5:
    
    if st.button("Floor Divison (⁄⁄)", key="btn_floor"):
        with st.popover("Click Me",key="key5"):
            st.write("Result :",a//b)

with col6:
    
    if st.button("For Remainder (﹪)", key="btn_remain"):
        with st.popover("Click Me",key="key6"):
            st.write("Result :",a%b)

with col7:
    
    if st.button("Square of 1st Num", key="btn_sq"):
        with st.popover("Click Me",key="key7"):
            st.write("Result :",a**2)  

with col8:
    
    if st.button("Square of 2nd Num", key="btn_sqq"):
        with st.popover("Click Me",key="key8"):
            st.write("Result :",b**2)  

st.write("")
col11,col12,col13,col14,col15 = st.columns(5)
with col15:
    st.write("")
    st.write("")
    st.write("")
    st.write("")

    st.write("Made by Ladan🎀")





class Calculator:
    def __init__(self,a,b):
        self.a = a
        self.b = b
        
    @staticmethod
    def Greet():
        print("\n")
        print(" POKIE CALCULATOR 🎀🎀:")
        print("\n")

    def calculation(self):
        print(f"1. Addition is : {self.a + self.b}")
        print(f"2. Subtraction is : {self.a - self.b}")
        print(f"3. Multiplicatin is :{self.a * self.b}")
        print(f"4. Divison is : {self.a / self.b}")
        print(f"5. Floor Divison is : {self.a // self.b}")
        print(f"6. Square of 'a' is : {self.a**2}")
        print(f"7. Square of 'b' is : {self.b**2}")
        print(f"8. Cube of 'a' is : {self.a**2}")
        print(f"9. Cube of 'b' is : {self.b**2}")
        print(f"10.f Remainder  of 'a'And 'b' is : {self.a % self.b}")
        print("\n")
        print("Thank you 🎀 ")
    
# a = int(input("Enter Your 1st Number :"))
# b = int(input("Enter Your 2nd Number :"))

# a = st.number_input("Enter your  1st number ")
# b = st.number_input("Enter your  2nd number ")
# if st.button("add"):
#     st.write("Result :",a+b)

N1 = Calculator(a,b)
N1.Greet()
N1.calculation()