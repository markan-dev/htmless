# HTMLess

## Overview

**HTMLess** is a tool that facilitates the conversion of `YAML` to `HTML` by utilizing a `macro-based` approach.

### Getting started

**HTMLess** will look for `HTML` and `MACROS` dicts in the [input.yaml](input.yaml) file.

Each `key, value` pair in `MACROS` is equivalent to `MACRO_ID: MACRO_CONTENT`, e.g.

```yaml
CONTAINER:
    class: container
```

**MACRO_ID**: `CONTAINER`

**MACRO_CONTENT**: `{class: container}`

In `HTML`, you define document structure. Here you can insert your `macros`.

### Attributes

Each macro can contain special keys that correspond to HTML attributes:

| Parameter name | Type              | Description                  |
| -------------- | ----------------- | ---------------------------- |
| `tag`          | `str\|None`       | sets tagName (default `div`) |
| `child`        | `list`            | adds children nodes          |
| `text`         | `str\|list`       | sets `textContent`           |
| `class`        | `str\|list`       | adds `classes`               |
| `attrs`        | `str\|list\|dict` | sets additional attributes   |

### `tag` and `child`

**Empty**:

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

> **Note** `<!doctype html>` is added automatically.

**Anonymous**:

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

**Named (id: `body_node`)**:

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

### `text`

**Single line**:

```yaml
HTML:
    tag: html
    text: hello world!
```

```html
<!doctype html>
<html>hello world!</html>
```

**Multi line**:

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

### `class`

**String**:

```yaml
HTML:
    tag: html
    class: cls1 cls2
```

```html
<!doctype html>
<html class="cls1 cls2"></html>
```

**List**:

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

### `attrs`

**Single**:

```yaml
HTML:
    tag: html
    attrs: attr1
```

```html
<!doctype html>
<html attr1=""></html>
```

**List**:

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

**Dict**:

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

### Macros

**String**:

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

**List**:

```yaml
MACROS:
    CLASS:
        - cls1
        - cls2

HTML:
    tag: html
    class: CLASS
```

```html
<!doctype html>
<html class="cls1 cls2"></html>
```

```yaml
MACROS:
    CLASS:
        - cls1
        - cls2

HTML:
    tag: html
    class: 
        - CLASS
        - cls3
```

```html
<!doctype html>
<html class="cls1 cls2 cls3"></html>
```

**Dict**:

```yaml
MACROS:
    LINK:
        tag: a
        text: click me
        attrs:
            href: "#"

HTML:
    tag: html
    child:
        - LINK
```

```html
<!DOCTYPE html>
<html>
    <a href="#">click me</a>
</html>
```

```yaml
MACROS:
    ATTRIBUTES:
        attr1: val1
        attr2: val2

HTML:
    tag: html
    attrs:
        ATTRIBUTES:
        attr3: val3
```

```html
<!doctype html>
<html attr1="val1" attr2="val2" attr3="val3"></html>
```

### Overriding Macro parameters

...

### Value Merging Rules

When merging values, `HTMLess` follows specific rules:

- **str + str**: first string is overwritten by a second string.
- **list + str**: The str is appended to the list.
- **list + list**: The two lists are merged into one.
- **dict + str**: A `listdict` with the str appended.
- **dict + list**: The result is a list.
- **dict + dict**: The result is a list.

> **Note** The order of merging does not matter.

### Parameterized Macros

To simplify the process of passing parameters, `HTMLess` allows the use of `parameterized macros`. By prefixing a value with a `$`, you indicate that it is a custom parameter rather than a static value.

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
              CLASS:
                  - cls1
                  - cls2
              TEXT: click me
```

```html
<!doctype html>
<html>
    <div class="container">
        <button class="cls1 cls2">click me</button>
    </div>
</html>
```

### Full example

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

will produce:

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

## Prerequisites

- [python](https://www.python.org/downloads/)

## Usage

1. Fill the [input.yaml](input.yaml) file.

1. Run:

```bash
python main.py
```

1. The `html` Result will be generated in the [output.html](output.html) file.

## License

This project is licensed under the `MIT` License. See the [LICENSE](LICENSE) file for details.
