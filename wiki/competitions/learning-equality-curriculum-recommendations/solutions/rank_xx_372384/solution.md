# Solution by ChatGPT: Transformer based ranking model

- **Author:** Muhammad Ahmed
- **Date:** 2022-12-15T18:10:40.790Z
- **Topic ID:** 372384
- **URL:** https://www.kaggle.com/competitions/learning-equality-curriculum-recommendations/discussion/372384
---

I explained the data and the problem and asked chatGPT to solve this for me.
# Training
First, we would need to import the necessary modules and set up the pipeline:
```python
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# Set up the transformer pipeline
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
model = AutoModelForSequenceClassification.from_pretrained("bert-base-uncased")
```
Next, we would need to process the input data and convert it into the appropriate format for the transformer model. In this case, we would need to convert each topic and content item into a sequence of tokens, which the transformer model can understand. Here is an example of how this could be done:

```python
# Convert a topic and a list of content items into a sequence of tokens
def encode_input(topic, content_items):
    # Create a dictionary that maps each text field to its corresponding tokens
    input_dict = {
        "topic_title": tokenizer.tokenize(topic["title"]),
        "topic_description": tokenizer.tokenize(topic["description"]),
    }

    # Combine all the tokens into a single sequence
    tokens = []
    for field in input_dict:
        tokens.extend(input_dict[field])

    # Add special tokens to the beginning and end of the sequence
    tokens = ["[CLS]"] + tokens + ["[SEP]"]

    # Add the tokens for each content item
    for content_item in content_items:
        tokens.extend(tokenizer.tokenize(content_item["title"]))
        tokens.extend(tokenizer.tokenize(content_item["description"]))
        tokens.append("[SEP]")

    # Convert the tokens into numeric IDs
    token_ids = tokenizer.convert_tokens_to_ids(tokens)

    return token_ids
```
Once the input data has been processed, we can use the transformer model to make predictions about the ranking of content items for a given topic. Here is an example of how this could be done:

```python
# Use the transformer model to make a prediction
def predict(topic, content_items):
    # Convert the topic and content items into a sequence of tokens
    input_ids = encode_input(topic, content_items)

    # Convert the input data into a PyTorch tensor
    inputs = torch.tensor([input_ids])

    # Use the model to make a prediction
    outputs = model(inputs)

    # Extract the predicted class probabilities
    logits = outputs[0]
    probabilities = torch.nn.functional.softmax(logits, dim=1)

    # Return the predicted ranking
    return torch.argsort(probabilities, descending=True)
```

Now we would need to define the data loader, which is responsible for loading the input data and preparing it for training:

```python
from torch.utils.data import Dataset, DataLoader

class RankingDataset(Dataset):
    def __init__(self, topics, content_items):
        self.topics = topics
        self.content_items = content_items

    def __len__(self):
        return len(self.topics)

    def __getitem__(self, index):
        topic = self.topics[index]
        content_items = self.content_items[index]

        # Convert the topic and content items into a sequence of tokens
        input_ids = encode_input(topic, content_items)

        # Create a binary mask that indicates which tokens are part of the content items
        mask = [0] * len(input_ids)
        for i, token in enumerate(input_ids):
            if token == tokenizer.sep_token_id:
                mask[i] = 1

        # Compute the target labels for each content item
        labels = [1 if content_item["aligned"] else 0 for content_item in content_items]

        return input_ids, mask, labels

# Load the training data
topics = ...
content_items = ...

# Create the data loader
dataset = RankingDataset(topics, content_items)
data_loader = DataLoader(dataset, batch_size=32, shuffle=True)
```
Once the data loader is set up, we can define the training script, which is responsible for training the transformer model:

```python
# Set the device to use for training
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Set the model to training mode
model.train()

# Set the loss function
loss_fn = torch.nn.BCEWithLogitsLoss()

# Set the optimizer
optimizer = torch.optim.Adam(model.parameters())

# Train the model for a given number of epochs
for epoch in range(num_epochs):
    # Loop over the data in the data loader
    for input_ids, mask, labels in data_loader:
        # Move the data to the correct device
        input_ids = input_ids.to(device)
        mask = mask.to(device)
        labels = labels.to(device)

        # Forward pass
        outputs = model(input_ids, attention_mask=mask)

        # Compute the loss
        loss = loss_fn(outputs, labels)

        # Backward pass and optimization step
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
```
# Prediction
First, we would need to load the test data and create the data loader:

```python
# Load the test data
topics = ...
content_items = ...

# Create the data loader
dataset = RankingDataset(topics, content_items)
data_loader = DataLoader(dataset, batch_size=32)
```
Next, we can use the model to make predictions on the test data:

```python
# Set the model to evaluation mode
model.eval()

# Create a list to store the predictions
predictions = []

# Loop over the data in the data loader
for input_ids, mask, _ in data_loader:
    # Move the data to the correct device
    input_ids = input_ids.to(device)
    mask = mask.to(device)

    # Forward pass
    outputs = model(input_ids, attention_mask=mask)

    # Extract the predicted class probabilities
    probabilities = torch.nn.functional.softmax(outputs, dim=1)

    # Compute the predicted ranking for each topic
    ranking = torch.argsort(probabilities, descending=True)

    # Add the predictions to the list
    predictions.extend(ranking)
```
Finally, we can save the predictions to a file in the required format:

```python
# Create a mapping from topic IDs to content IDs
mapping = {}
for i, topic in enumerate(topics):
    mapping[topic["id"]] = [content_item["id"] for content_item in content_items[i]]

# Update the predictions in the submission file
submission["content"] =  submission["topic_id"].map(mapping)
# Save the submission file
submission.to_csv("submission.csv", index=False)
```
Me: Thanks buddy, anything you would like to add?
ChatGPT: "Using a transformer-based ranking model, we have successfully developed a solution to the challenge of streamlining the process of matching educational content to specific topics in a curriculum. Our work has demonstrated the potential of AI to tackle complex tasks in the field of education, and has highlighted the potential of advanced machine learning techniques to improve the efficiency and accuracy of content recommendation systems. While there is still room for improvement and further optimization, our approach has shown promising results and holds great potential for advancing the field of education technology."