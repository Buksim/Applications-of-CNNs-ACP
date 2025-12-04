def Generate_CNN_Document(App1, App2):
    Content = f"""
Detailed Document on Two Applications of Convolutional Neural Networks (CNNs)
------------------------------------------------------------------------------

1. {App1}
-------------------------
Convolutional Neural Networks are widely applied in {App1.lower()}. CNNs automatically
extract key features using convolutional filters, reducing the need for manual
feature engineering. This application benefits from CNNs because they excel at
recognizing spatial patterns and structures within data. For example, CNNs can
learn shapes, textures, and hierarchical patterns that help improve accuracy and
decision-making in {App1.lower()} tasks.

Typical uses include:
- Pattern recognition
- Feature extraction
- Data classification
- Automated analysis

2. {App2}
-------------------------
Another important application of CNNs is {App2.lower()}. In this field, CNNs can
analyze complex data by learning both low-level and high-level patterns. The
convolutional layers help the network identify meaningful structures, while
pooling layers reduce complexity and improve performance. This makes CNNs highly
efficient for tasks that require precise detection, recognition, or prediction.

Common benefits in {App2.lower()} include:
- Increased accuracy
- Better feature learning
- Reduced need for manual processing
- Ability to learn from large datasets

------------------------------------------------------------------------------

Conclusion
----------
Convolutional Neural Networks play a major role in modern artificial intelligence.
Their ability to automatically learn features, detect patterns, and analyze
high-dimensional data makes them extremely powerful. The above two applications
demonstrate how CNNs are changing various industries and improving intelligent
systems.
"""

    with open("CNN_Applications.txt", "w") as file:
        file.write(Content)

    print("Document Created Successfully! (CNN_Applications.txt)")

# Main Program
print("CNN Applications Document Generator")
App1 = input("Enter the First Application of CNNs: ")
App2 = input("Enter the Second Application of CNNs: ")

Generate_CNN_Document(App1, App2)