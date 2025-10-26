def test_break():
    for x in "python":
        if(x == "o"):
            break
        print(x,end=" ")

def test_continue():
    for x in "python":
        if(x == "o"):
            continue
        print(x,end=" ")

test_break()
test_continue() 