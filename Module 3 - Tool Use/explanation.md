# Module 3: Tool Use

Tools are ordinary functions an agent can request. A useful tool description tells the model what
the function does and when to use it. Parameters should be typed and validated before execution;
the returned value becomes an observation for the next reasoning step.

The example asks for the current time and calculates compound interest using plain Python
functions. The calculator uses arithmetic directly—never `eval` on generated expressions.

![Model selects and calls a tool](diagram.svg)

## Example from this topic

Run:

```bash
python "Module 3 - Tool Use/example.py"
```

The example prints function descriptions and calls the clock and interest calculator with explicit
arguments. An API key is not needed.
