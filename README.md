# HTMLess

## Overview

**HTMLess** is a tool that converts `yaml` to `html`. It works by inserting `dict`, `list`, and `value` macros and then building `html` tree.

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
<!DOCTYPE html>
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
