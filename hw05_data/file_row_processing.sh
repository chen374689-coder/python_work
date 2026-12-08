#!/usr/bin/env bash
set -euo pipefail

input_text=mobydick.txt
rows_file=rows.txt
output_file=post_processing_file.txt

: > "$output_file"

count=0
while IFS= read -r row || [ -n "$row" ]; do
    row="${row//$'\r'/}"
    [ -z "$row" ] && continue

    line=$(sed -n "${row}p" "$input_text")
    echo "Row ${row}: ${line}"
    echo "$line" >> "$output_file"
    count=$((count + 1))
done < "$rows_file"

echo "Total processed rows: ${count}"
