# awesome-esp32

**Developer preview · MIT**

## Purpose

Plan ESP32 GPIO state changes with an explicit active-low mapping. This compact, original exercise turns the curated reading list into a reproducible decision or invariant.

## Official reading path

- [ESP-IDF GPIO API](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/gpio.html)
- [ESP-IDF get started guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/get-started/index.html)

## Reproduce

Prerequisites: Python 3.12 or later.

Run:

```sh
python -m unittest -v
```

The tests use small synthetic inputs, require no credentials, and make no network calls.

## Example

Run the commands above to verify the documented invariant. Change one synthetic input, rerun the checks, and compare the resulting decision without modifying source links.

## Limitations

The exercise is an offline logic model. It does not flash firmware, reserve pins, validate electrical limits, debounce inputs or test an ESP32 board.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

