import streamlit as st

def calculate(num1, num2, operation):
    if operation == "Add":
        return num1 + num2
    elif operation == "Subtract":
        return num1 - num2
    elif operation == "Multiply":
        return num1 * num2
    elif operation == "Divide":
        if num2 == 0:
            return "Error: Division by zero"
        else:
            return num1 / num2

def main():
    st.title("Simple Calculator")
    st.write("A simple web-based calculator to perform basic arithmetic operations.")

    num1 = st.number_input("Enter the first number:")
    num2 = st.number_input("Enter the second number:")
    operation = st.selectbox("Select an operation:", ["Add", "Subtract", "Multiply", "Divide"])

    if st.button("Calculate"):
        result = calculate(num1, num2, operation)
        st.success(f"The result is: {result}")

if __name__ == "__main__":
    main()