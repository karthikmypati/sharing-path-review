# Sharing Path Review

Trace downstream systems that receive data from a given source. Report one shortest sharing path per recipient, even when the inventory contains cycles.

Use synthetic or approved local data. Keep real logs, identifiers and credentials out of version control. This is a focused review aid, and its results require human verification.

## Run locally

Use Python 3.11 or newer. All dependencies are in the standard library.

~~~sh
python main.py
python main.py example.json
python test_main.py
~~~

Copy the sample to a file outside this repository to try your own values. Pass its path to the program or use `python main.py -` to read JSON from standard input. The program writes its result to standard output. It makes no network calls.

## Example input

~~~json
{
  "start": "shop",
  "flows": [
    [
      "shop",
      "billing"
    ],
    [
      "billing",
      "archive"
    ],
    [
      "archive",
      "shop"
    ]
  ]
}
~~~

## Expected output

~~~json
{
  "billing": [
    "shop",
    "billing"
  ],
  "archive": [
    "shop",
    "billing",
    "archive"
  ]
}
~~~

## Second case

For this input

~~~json
{
  "start": "desk",
  "flows": []
}
~~~

the result is

~~~json
{}
~~~

## Reuse

Import `analyze` from `main.py` to call the same logic on a decoded JSON value. Match the field names, types and units in the examples. The tests check both cases above. The examples use illustrative data.
