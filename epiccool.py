import matplotlib.pyplot as plt
import numpy as np
data1 = {
      "Monday": 12, 
      "Tuesday":15,
      "Wednesday": 11, 
      "Thursday": 9, 
      "Friday": 1, 
      "Saturday": 9, 
      "Sunday":21
}

data2 = {
    "Monday": 17, 
    "Tuesday": 5,
    "Wednesday": 2, 
    "Thursday": 11, 
    "Friday": 1, 
    "Saturday": 8, 
    "Sunday": 29
}

days = list(data1.keys())
values1 = list(data1.values())
values2 = list(data2.values())

width = 0.4
Ax = np.arange(len(days))
fig, a = plt.subplots(figsize=(12,6))

a.bar(Ax - width/2, values1, width, label="Data 1", color='skyblue')
a.bar(Ax + width/2, values2, width, label="Data 2", color='orange')

a.set_xticks(Ax)
a.set_xticklabels(days)
a.set_ylabel("Births per day")
a.set_xlabel("Days of the Week")
a.set_title("Births Comparison per Day")
a.legend()

plt.tight_layout()
plt.show()