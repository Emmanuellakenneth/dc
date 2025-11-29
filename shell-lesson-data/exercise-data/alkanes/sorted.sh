#sort files by thier length.
#usage: bash sprted.sh one_or_more_filenames
wc -l "$@" | sort -n
