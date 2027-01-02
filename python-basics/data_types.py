
# Python Data Types

# 1. Integer (int)
age = 21
number_of_stocks = 50

print("INTEGER TYPE")
print("Age:", age)
print("Number of Stocks:", number_of_stocks)
print("Data Type:", type(age))


# 2. Float (float)
stock_price = 245.75
investment_amount = 50000.50

print("\nFLOAT TYPE")
print("Stock Price:", stock_price)
print("Investment Amount:", investment_amount)
print("Data Type:", type(stock_price))


# 3. String (str)
researcher_name = "Kiran Mer"
career = "Quantitative Researcher"

print("\nSTRING TYPE")
print("Researcher Name:", researcher_name)
print("Career:", career)
print("Data Type:", type(researcher_name))


# 4. Boolean (bool)
is_market_open = True
is_profitable = False

print("\nBOOLEAN TYPE")
print("Market Open:", is_market_open)
print("Profitable:", is_profitable)
print("Data Type:", type(is_market_open))


# 5. List
stock_prices = [245.75, 250.50, 248.25, 260.00]

print("\nLIST TYPE")
print("Stock Prices:", stock_prices)
print("Data Type:", type(stock_prices))


# 6. Tuple
market_indices = (22000, 22500, 23000)

print("\nTUPLE TYPE")
print("Market Indices:", market_indices)
print("Data Type:", type(market_indices))


# 7. Set
unique_stock_prices = {100, 200, 300, 100, 200}

print("\nSET TYPE")
print("Unique Stock Prices:", unique_stock_prices)
print("Data Type:", type(unique_stock_prices))


# 8. Dictionary
portfolio = {
    "stock": "ABC",
    "quantity": 100,
    "price": 250.50
}

print("\nDICTIONARY TYPE")
print("Portfolio:", portfolio)
print("Stock Name:", portfolio["stock"])
print("Data Type:", type(portfolio))


# 9. None Type
market_data = None

print("\nNONE TYPE")
print("Market Data:", market_data)
print("Data Type:", type(market_data))


# 10. Complex Number
complex_number = 5 + 3j

print("\nCOMPLEX TYPE")
print("Complex Number:", complex_number)
print("Data Type:", type(complex_number))


# 11. Type Conversion
price = 250
converted_price = float(price)

print("\nTYPE CONVERSION")
print("Original Value:", price)
print("Converted Value:", converted_price)
print("Converted Data Type:", type(converted_price))
