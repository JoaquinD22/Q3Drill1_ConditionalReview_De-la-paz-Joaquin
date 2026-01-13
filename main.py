
from pyscript import document 

def compute_average(event):
    score1 = float(document.getElementById("score1").value)
    score2 = float(document.getElementById("score2").value)
    score3 = float(document.getElementById("score3").value)
    score4 = float(document.getElementById("score4").value)

    average = (score1 + score2 + score3 +score4) / 4

    if average >= 100:
        result = "PEAKEST, AWES0MEST, COOLEST, GYARUEST, ADOBOEST ADO FAN"
    #elifs is a type of conditional statement where it double checks if there's another true statement if the first, or the if, statement is false    
    elif average >= 90:
        result = "awesome epic ado fan"
    #you can add as many elifs as you wants as long as there is a starting condition (if condition) and an ending condition (else statement)
    elif average >= 85:
        result = "good ado fan"
    elif average >= 80:
        result = "ok ado fan ig"
    else:
        result = "not a true ado fan."

    
    document.getElementById("average").innerText = str(round(average, 2))
    document.getElementById("result").innerText = result
        