from pyscript import display, document

display()
def ave(e): 
    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)

    average = (num1 + num2) / 2
# Determines if the average is passing or failing
    if average > 75:
        result = "Passed! Good Job"

    else:
        result = "Failed, aim higher next time!"

   
    document.getElementById("average").innerText = f"Average: {average:.2f}"
    document.getElementById("result").innerText = result