import json


num = 1000
labels = ["cat", "dog"]
split = (0.7, 0.2, 0.1)
dataset = []


train_start = 0
train_end = int(split[0] * num)
for i in range(train_start, train_end):
    for label in labels:
        dataset.append(
            {
                "url": f"https://github.com/singtown-ai/singtown-ai-datasets/raw/main/images/{label}.{i}.jpg",
                "subset": "TRAIN",
                "classification": label,
            }
        )

valid_start = train_end
valid_end = int((split[0] + split[1]) * num)
for i in range(valid_start, valid_end):
    for label in labels:
        dataset.append(
            {
                "url": f"https://github.com/singtown-ai/singtown-ai-datasets/raw/main/images/{label}.{i}.jpg",
                "subset": "VALID",
                "classification": label,
            }
        )

test_labels = []
test_start = valid_end
test_end = num
for i in range(test_start, test_end):
    for label in labels:
        dataset.append(
            {
                "url": f"https://github.com/singtown-ai/singtown-ai-datasets/raw/main/images/{label}.{i}.jpg",
                "subset": "TEST",
                "classification": label,
            }
        )

with open(f"../classification-{len(labels) * num}.json", "w") as f:
    json.dump(dataset, f, indent=4)
