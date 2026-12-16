"""Run with python test_insights.py."""
from analytics import load_data, get_summary
from insights import answer_question

df=load_data()
for question,expected in [
    ("Which region has the highest sales?", "South"),
    ("Which region has the highest profit?", "South"),
    ("Which product has the highest sales?", "Laptop"),
    ("Which category is most profitable?", "Electronics"),
]:
    result=answer_question(question,df)
    assert result[1].index[0] == expected, question
peak=answer_question("Which month has the highest revenue?",df)
assert peak[1].iloc[0] == peak[1].max()
assert answer_question("Give overall summary",df)[1] == get_summary(df)
assert answer_question("Unrelated question",df) is None
assert answer_question("",df) is None
north=df[df.region=="North"]
assert answer_question("Which region has the highest sales?",north)[1].index[0] == "North"
assert answer_question("Best sales region",df.iloc[0:0]) is None
print("All insight tests passed.")
