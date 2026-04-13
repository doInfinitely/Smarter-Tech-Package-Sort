# Package Sorting - Robotic Arm Dispatcher

A function that dispatches packages to the correct stack based on their volume and mass.

## Rules

| Stack        | Condition                  |
|--------------|----------------------------|
| **STANDARD** | Not bulky and not heavy     |
| **SPECIAL**  | Bulky or heavy (not both)   |
| **REJECTED** | Both bulky and heavy        |

- **Bulky**: volume >= 1,000,000 cm³ or any dimension >= 150 cm
- **Heavy**: mass >= 20 kg

## Usage

```python
from sort import sort

sort(10, 10, 10, 5)      # "STANDARD"
sort(150, 1, 1, 1)       # "SPECIAL"
sort(200, 200, 200, 30)  # "REJECTED"
```

## Run Tests

```bash
python -m unittest test -v
```
