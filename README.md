# HTMLess

## Overview

**HTMLess** is a tool that facilitates the conversion of any dictionary (in this example, from a `YAML` file) to `HTML` by utilizing a `macro-based` approach.

## Example script

To better understand how it works, you can use the example [script](example.py):

1. Create a venv:

```bash
python3 -m venv .venv
```

2. Activate it:

```bash
source .venv/bin/activate
```

3. Install required packages:

```bash
pip install -r requirements.txt
```

4. Run the script:

```bash
python example.py <input_file_path> <output_file_path>
```

I recommend copying the examples below and experimenting with them to see what is generated.

This script will look for `HTML` and `MACROS` dictionaries in the specified `input_file_path` and generate HTML output in the `output_file_path`.

In the `MACROS` dictionary, each `key`: `value` pair represents an `id`: `body` structure. For example:

```yaml
MACROS:
    CONTAINER:
        class: container
```

In this case, the macro `id` is `CONTAINER`, and its `body` is `{class: container}`.

In the `HTML` dictionary, you can define `document structure`. Here you can insert your `macros`.

## Attributes

Each macro can contain special keys that correspond to `DOM` attributes:

| Name    | Type              | DOM           |
| ------- | ----------------- | ------------- |
| `tag`   | `str\|None`       | `tagName`     |
| `child` | `list`            | `children`    |
| `text`  | `str\|list`       | `textContent` |
| `class` | `str\|list`       | `className`   |
| `attrs` | `str\|list\|dict` | `attributes`  |

## `tag` and `child`

### Empty:

```yaml
HTML:
    tag: html
    child:
        - body
```

```html
<!doctype html>
<html>
    <body></body>
</html>
```

### Anonymous:

```yaml
HTML:
    tag: html
    child:
        - tag: body
          child:
              - tag: span
```

```html
<!doctype html>
<html>
    <body>
        <span></span>
    </body>
</html>
```

### Named:

```yaml
HTML:
    tag: html
    child:
        - body_node:
              tag: body
              child:
                  - input_node:
                        tag: input
```

```html
<!doctype html>
<html>
    <body>
        <input>
    </body>
</html>
```

### Default:

```yaml
HTML:
    # tag: div
    child:
        - tag: # div
```

```html
<!doctype html>
<div>
    <div></div>
</div>
```

## `text`

### Single line:

```yaml
HTML:
    tag: html
    text: hello world!
```

```html
<!doctype html>
<html>hello world!</html>
```

### Multi line:

```yaml
HTML:
    tag: html
    text:
        - hello
        - world!
```

```html
<!doctype html>
<html>hello
world!</html>
```

## `class`

### String:

```yaml
HTML:
    tag: html
    class: cls1 cls2
```

```html
<!doctype html>
<html class="cls1 cls2"></html>
```

### List:

```yaml
HTML:
    tag: html
    class:
        - cls1
        - cls2 cls3
```

```html
<!doctype html>
<html class="cls1 cls2 cls3"></html>
```

## `attrs`

### Single:

```yaml
HTML:
    tag: html
    attrs: attr1
```

```html
<!doctype html>
<html attr1=""></html>
```

### List:

```yaml
HTML:
    tag: html
    attrs:
        - attr1
        - attr2: val
```

```html
<!doctype html>
<html attr1="" attr2="val"></html>
```

### Dict:

```yaml
HTML:
    tag: html
    attrs:
        attr1: val
        attr2:
```

```html
<!doctype html>
<html attr1="val" attr2=""></html>
```

## Macros

### String:

```yaml
MACROS:
    TAG: html

HTML:
    tag: TAG
```

```html
<!doctype html>
<html></html>
```

### List:

```yaml
MACROS:
    CLASS:
        - cls1
        - cls2

HTML:
    tag: html
    class: CLASS
    child:
        - class:
              - CLASS
              - cls3
```

```html
<!doctype html>
<html class="cls1 cls2">
    <div class="cls1 cls2 cls3"></div>
</html>
```

### Dict:

```yaml
MACROS:
    ATTRIBUTES:
        attr1: val1
        attr2: val2

HTML:
    tag: html
    attrs: ATTRIBUTES
    child:
        - attrs:
              ATTRIBUTES: # Note the semicolon here.
              attr3: val3
```

```html
<!doctype html>
<html attr1="val1" attr2="val2">
    <div attr1="val1" attr2="val2" attr3="val3"></div>
</html>
```

## Modifying Macros

```yaml
MACROS:
    BUTTON:
        tag: button
        child:
            - span_node:
                  tag: span
                  text: click me

HTML:
    tag: html
    child:
        - BUTTON: # Note the semicolon here.
          attrs: disabled
          child:
              - span_node:
                    text: do not click
```

```html
<!doctype html>
<html>
    <button disabled="">
        <span>do not click</span>
    </button>
</html>
```

## Parameterized Macros

To simplify the process of modifying parameters, **HTMLess** allows the use of `parameterized macros`. By prefixing a value with a `$`, you indicate that it is a custom parameter rather than a static value.

```yaml
MACROS:
    BUTTON_CONTAINER:
        class: container
        child:
            - inner:
                  tag: button
                  class: $CLASS
                  text: $TEXT
HTML:
    tag: html
    child:
        - BUTTON_CONTAINER:
              TEXT: click me
              CLASS:
                  - cls1
                  - cls2
```

> **Note** When setting macro parameter values, you should omit the `$` sign.

```html
<!doctype html>
<html>
    <div class="container">
        <button class="cls1 cls2">click me</button>
    </div>
</html>
```

## Full example

```yaml
MACROS:
    DOCUMENT:
        tag: html
        attrs:
            lang: en
        child:
            - head:
                  tag: head
                  child:
                      - tag: meta
                        attrs:
                            charset: utf-8
                      - tag: meta
                        attrs:
                            name: viewport
                            content: width=device-width, initial-scale=1
            - body:
                  class: $CLASS
                  tag: body

    CONTAINER:
        class: container grid col-3
        child: $CHILD

    CARD:
        class: card mb-3
        attrs:
            style: "max-width: 18rem;"
        child:
            - header:
                  class:
                      - card-header
                      - $CLASS
                  text: $HEADER
            - body:
                  class:
                      - card-body
                      - $CLASS
                  child:
                      - title:
                            tag: h5
                            class: card-title
                            text: $TITLE
                      - text:
                            tag: p
                            class: card-text
                            text: $TEXT

HTML:
    DOCUMENT:
        CLASS: text-bg-dark
    child:
        - body:
              child:
                  - CARD:
                        CLASS: text-bg-primary
                        HEADER: Header1
                        TITLE: Title1
                        TEXT: Card Content1
                  - CONTAINER:
                        CHILD:
                            - CARD:
                              class:
                                  - extra
                              child:
                                  - span
                                  - text_box:
                                        text: example_text
```

```html
<!doctype html>
<html lang="en">
    <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
    </head>
    <body class="text-bg-dark">
        <div style="max-width: 18rem;" class="card mb-3">
            <div class="card-header text-bg-primary">Header1</div>
            <div class="card-body text-bg-primary">
                <h5 class="card-title">Title1</h5>
                <p class="card-text">Card Content1</p>
            </div>
        </div>
        <div class="col-3 container grid">
            <div style="max-width: 18rem;" class="card extra mb-3">
                <div class="card-header"></div>
                <div class="card-body">
                    <h5 class="card-title"></h5>
                    <p class="card-text"></p>
                </div>
                <span></span>
                <div>example_text</div>
            </div>
        </div>
    </body>
</html>
```

## Limitations

> **Warning** **HTMLess** uses recursion, which limits its ability to handle a large number of macros.

## Prerequisites

- [python](https://www.python.org/downloads/)

## Usage

**HTMLess** exports the `create_html` function:

```py
def create_html(root: dict, macros: dict | None = None) -> str:
    ...
```

- `root`: A `dictionary` representing the `document structure`.
- `macros` An optional `dictionary` of `macros`.
- It returns A `string` containing the generated `HTML` output.

## License

This project is licensed under the `MIT` License. See the [LICENSE](LICENSE) file for details.
