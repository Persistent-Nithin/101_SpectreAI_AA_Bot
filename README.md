# 101_SpectreAI_AA_Bot

Automation Anywhere bot for OrangeHRM login automation.

## What it does

1. Opens OrangeHRM in Chrome
2. Sets username from list variable `$vlsUserNAme[1]$`
3. Sets password from Credential Vault
4. Clicks login button
5. Navigates to My Information

## Known Bug

Accessing `$vlsUserNAme[1]$` without a bounds check on the list causes:

```
Invalid argument supplied to 'list', index '1' is invalid or out of bound.
```

This happens when `vlsUserNAme` is empty (e.g. no data returned from upstream source).

## Fix

Add a list size check before accessing index 1. If list size is 0, log an error and exit gracefully.
