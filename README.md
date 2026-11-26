# ticket-aging

Group unresolved service tickets by age.

Provide an as_of date and tickets with id, opened date and closed boolean. Threshold is seven calendar days.

## Run

Python 3.10 or newer, standard library only. From this folder:

```sh
python app.py example.json
python -m unittest -v
```

See [the sample input](example.json) and [expected report](expected.json). The tool reads one local file and prints JSON. Calculations are in `run` in [app.py](app.py).
