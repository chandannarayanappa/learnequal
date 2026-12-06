# LearnEqual

Find learning resources that fit language, format and connectivity needs.

Curate a catalog with a language, delivery format, offline flag and estimated minutes. Search applies exact case-insensitive language and format filters, then orders eligible resources by duration and title. The catalog is operator-supplied. Verify accessibility claims and resource suitability before sharing.

## Run

Use Python 3.11 or later. The app uses only the standard library.

```sh
python -m unittest discover -s tests -v
python app.py --port 8770
```

Open http://127.0.0.1:8770, edit the synthetic example and choose **Run analysis**. Read the result table or expand the JSON report. Each array is capped at 300 rows. See [example.json](example.json) for keys and value types.

## Architecture

The loopback HTTP handler accepts one bounded form submission, decodes the JSON, and calls the pure `analyze` function. Validation checks each row before rendering. The result table and JSON are escaped before delivery to the browser. Source and results stay in request memory. The app has zero runtime package dependencies and makes zero external requests.

## Deployment

Extract the tested source artifact produced by the GitHub Actions workflow. Run the commands above on the destination machine and connect using that machine's browser. Keep the app bound to loopback. The server is designed for local operation. Public or multi-user operation would require a separate production server and access controls.
