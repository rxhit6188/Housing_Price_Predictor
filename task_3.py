## Sort a Dictionary by Values (Ascending & Descending)

scores = {"alice": 50, "bob": 80, "charlie": 70}

### Sort by values Ascending
soreted_asc = dict(sorted(scores.items(), key=lambda x:x[1]))
print(soreted_asc)

### Sort by values Descending
sorted_des = dict(sorted(scores.items(), key=lambda x:x[1],reverse=True))
print(sorted_des)