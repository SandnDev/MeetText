<div align="center">
  <img src="./favicon.svg" alt="TextMatch logo">
  <h1>Text Matching library for Python </h1>
</div>

# MeetText

A high-performance text matching library for Python, powered by C++.

## Description

MeetText provides multiple fuzzy matching algorithms through native C++ implementations with RapidFuzzy exposed to Python.


## Warning

**Currently, only ASCII text is supported.**

## Usage

```python
import meettext as mt

indel = mt.IndelAlgorithm(min_score=50)

# Returns a similarity score between 0 and 100
score = indel.match(input="I love Python", target="I hate Python")

print(score)
```

## Installation
### Clone
```bash
git clone https://github.com/SandnDev/MeetText.git
```
### Install uv 

```bash
# from github adding
uv add git+https://github.com/SandnDev/MeetText.git
```
