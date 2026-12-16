Guild Party Finder

Story: Your MMO has n players, numbered 0 to n-1. Player i has combat level levels[i]. Everyone starts in a solo party. The server then processes a list of invites in order. Invite [a, b] means player a asks to team up with player b.

If a and b are already in the same party, nothing happens.
Otherwise their two whole parties would merge. If the merged party's total level would exceed cap, the invite is rejected and nothing changes.
Otherwise the parties merge.

Input:

levels: integer array of length n
cap: integer
invites: list of [a, b] pairs

Output: An integer array. The first element is the number of rejected invites. The rest are the total levels of the final parties, sorted in descending order.

Constraints:

1 ≤ n ≤ 10^5
1 ≤ levels[i] ≤ 10^4
max(levels) ≤ cap ≤ 10^9
0 ≤ invites.length ≤ 2·10^5
0 ≤ a, b < n (a may equal b)

Example 1

levels = [3,5,2,4], cap = 9
invites = [[0,1],[2,3],[1,2],[0,3]]
Output: [2, 8, 6]
0 and 1 merge, total 8.
2 and 3 merge, total 6.
Inviting 1 and 2 would make 14, so it is rejected.
Inviting 0 and 3 would make 14, so it is rejected.

Example 2

levels = [1,1,1,1,1], cap = 3
invites = [[0,1],[1,2],[0,2],[3,4],[2,3],[2,4]]
Output: [2, 3, 2]
0, 1 and 2 merge, total 3.
The invite [0,2] changes nothing, since they are already together.
3 and 4 merge, total 2.
Inviting 2 and 3 would make 5, so it is rejected.
Inviting 2 and 4 would make 5, so it is rejected.

Python

python
from typing import List

def party_finder(levels: List[int], cap: int, invites: List[List[int]]) -> List[int]:
    ...

C#

csharp
public class Solution {
    public int[] PartyFinder(int[] levels, int cap, int[][] invites) {
        // your code here
    }
}