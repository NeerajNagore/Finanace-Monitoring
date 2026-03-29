import matplotlib.pyplot as plt

def pie_chart(labels, values):
    fig, ax = plt.subplots()
    ax.pie(values, labels=labels, autopct="%1.1f%%")
    return fig

def bar_chart(labels, values):
    fig, ax = plt.subplots()
    ax.bar(labels, values)
    return fig