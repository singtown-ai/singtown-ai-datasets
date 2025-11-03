from pathlib import Path
import json

num = 1000
labels_path = Path(__file__).parent / "labels"
labels = ["cat", "dog"]


def convert_yolo(label_files, subset):
    dataset = []
    for label_file in label_files:
        with open(label_file, "r") as f:
            lines = f.readlines()

        annotations = []

        for line in lines:
            class_id, cx, cy, w, h = line.strip().split()
            annotations.append(
                {
                    "label": labels[int(class_id)],
                    "xmin": float(cx) - float(w) / 2,
                    "ymin": float(cy) - float(h) / 2,
                    "xmax": float(cx) + float(w) / 2,
                    "ymax": float(cy) + float(h) / 2,
                }
            )
        dataset.append(
            {
                "url": f"https://github.com/singtown-ai/singtown-ai-datasets/raw/main/images/{label_file.stem}.jpg",
                "subset": subset,
                "object_detection": annotations,
            }
        )
    return dataset


def gen_subsets(num, split=(0.7, 0.2, 0.1)):
    train_labels = []
    train_start = 0
    train_end = int(split[0] * num)
    for i in range(train_start, train_end):
        for label in labels:
            train_labels.append(labels_path / f"{label}.{i}.txt")

    valid_labels = []
    valid_start = train_end
    valid_end = int((split[0] + split[1]) * num)
    for i in range(valid_start, valid_end):
        for label in labels:
            valid_labels.append(labels_path / f"{label}.{i}.txt")

    test_labels = []
    test_start = valid_end
    test_end = num
    for i in range(test_start, test_end):
        for label in labels:
            test_labels.append(labels_path / f"{label}.{i}.txt")
    return train_labels, valid_labels, test_labels


train_labels, valid_labels, test_labels = gen_subsets(num)

dataset = convert_yolo(train_labels, "TRAIN")
dataset += convert_yolo(valid_labels, "VALID")
dataset += convert_yolo(test_labels, "TEST")

with open(f"object-detection-{len(labels) * num}.json", "w") as f:
    json.dump(dataset, f, indent=4)
