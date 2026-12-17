# JSON Cleanup

A small Python program for the JSON Cleanup Sprint bounty.

It reads a JSON array of records from stdin, keeps the first record
for each id, sorts the survivors by ascending numeric id, and writes
the resulting JSON array to stdout with every field preserved.

## Usage

    echo '[{"id":2,"name":"b"},{"id":1,"name":"a"},{"id":2,"name":"dup"}]' | python3 main.py

Output:

    [{"id":1,"name":"a"},{"id":2,"name":"b"}]

## License

MIT