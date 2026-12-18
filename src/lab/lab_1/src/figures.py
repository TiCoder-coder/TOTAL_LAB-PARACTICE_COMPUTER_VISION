import matplotlib.pyplot as plt
import numpy as np


def grid(items, ncols=3):
    nrows = int(np.ceil(len(items) / ncols)) if items else 1
    figure, axes = plt.subplots(nrows, ncols, figsize=(4 * ncols, 3.4 * nrows), squeeze=False)
    for index, axis in enumerate(axes.flat):
        if index >= len(items):
            axis.axis("off")
            continue
        item = items[index]
        image = item["image"]
        axis.imshow(image, cmap=item.get("cmap"), vmin=item.get("vmin"), vmax=item.get("vmax"))
        label = item.get("label", "")
        shape = np.asarray(image).shape
        size_text = f"{shape[1]} x {shape[0]}" if len(shape) >= 2 else str(shape)
        axis.set_title(f"{label}\n{size_text}", fontsize=9)
        axis.axis("off")
    figure.tight_layout()
    return figure


def save_grid(figure, path, dpi=110):
    figure.savefig(path, dpi=dpi, bbox_inches="tight")
    plt.close(figure)
    return path
