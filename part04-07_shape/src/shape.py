# Copy here code of line function from previous exercise and use it in your solution
# You can test your function by calling it within the following block

def line(number, text):
    if text == "":
        print("*"*number)
    else:
        print(text[0]*number)

def shape(size_triangle_and_width_rectangle, tail_triangle, height_rectangle, tail_rectangle):
    
    index = 1
    while index <= size_triangle_and_width_rectangle:        
        line(index, tail_triangle)
        index+=1   

    while height_rectangle >= 1:        
            line(size_triangle_and_width_rectangle, tail_rectangle)
            height_rectangle-=1          

if __name__ == "__main__":
    shape(5, "X", 3, "*")