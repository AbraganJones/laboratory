Analysis Questions
3. Why is deque better than a list for the queue task (Python Software Foundation, n.d.)?
A deque is better than a list because it allows fast removal of the first element using popleft().
4. What would go wrong if you used a list instead of a set to count unique visitors?
If I used a list, duplicate visitor IDs would remain, which could result in counting the same visitor more than once. A set automatically removes duplicates.
