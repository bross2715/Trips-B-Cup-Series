import json
# order per driver: Overall, Superspeedway, Speedway, Intermediate, Short, Concrete, Road, Martinsville
T="""Denny Hamlin|99 78 99 99 97 99 76 97
Ryan Blaney|95 99 79 90 99 99 92 97
Kyle Larson|94 87 88 93 92 96 90 92
Christopher Bell|92 84 74 91 93 98 91 88
Chase Briscoe|91 75 82 92 93 95 86 84
Tyler Reddick|91 96 82 97 88 89 94 80
Ty Gibbs|90 78 82 90 90 92 90 91
Joey Logano|88 94 83 87 98 82 76 97
Chase Elliott|87 96 77 89 82 92 86 99
Chris Buescher|86 91 87 86 79 81 86 67
William Byron|86 81 81 87 85 77 90 91
Bubba Wallace|86 91 84 87 87 84 75 86
Brad Keselowski|83 88 87 82 82 77 68 72
Carson Hocevar|82 88 83 75 81 85 65 69
Austin Cindric|79 85 71 86 80 68 78 83
Corey Heim|79 69 85 70 79 66 87 78
Ross Chastain|78 88 71 76 84 76 76 78
Alex Bowman|77 81 71 80 79 71 78 75
Erik Jones|77 78 89 71 71 73 65 66
Daniel Suarez|77 79 83 78 71 68 76 69
Ryan Preece|75 81 67 76 75 76 80 85
Shane van Gisbergen|75 76 56 64 71 62 99 79
Michael McDowell|73 73 66 67 70 70 92 70
Zane Smith|73 79 63 69 66 76 77 59
Josh Berry|72 70 66 69 85 65 59 83
A.J. Allmendinger|71 73 63 69 70 65 86 63
Justin Allgaier|70 63 70 65 71 84 72 72
Todd Gilliland|69 76 60 64 74 68 71 74
Ricky Stenhouse Jr.|69 81 62 69 61 70 60 64
John Hunter Nemechek|68 70 74 64 63 65 71 61
Austin Dillon|66 73 57 61 74 65 62 69
Connor Zilisch|65 61 55 61 67 46 83 63
Riley Herbst|64 66 63 67 65 66 68 56
Jesse Love|64 60 58 65 68 49 71 68
Cole Custer|64 69 66 61 62 57 67 74
Noah Gragson|62 72 57 61 65 63 63 62
Austin Hill|61 65 61 62 57 56 74 59
Ty Dillon|60 73 52 57 61 58 59 63
Corey LaJoie|60 69 57 60 49 57 64 54
Daniel Dye|56 57 49 59 58 60 55 55
Jimmie Johnson|54 63 45 46 67 50 55 59
Kevin Magnussen|52 43 44 47 45 41 70 54
Cody Ware|52 66 50 48 50 50 55 52
Chandler Smith|49 61 45 48 54 47 52 55
J.J. Yeley|45 51 54 40 44 42 40 43
B.J. McLeod|44 54 40 46 44 40 52 47
Chad Finchum|43 46 44 40 40 42 50 40
Burt Myers|40 40 41 45 45 44 48 46"""
COLS=['ovr','ss','spd','int','short','con','road','mart']
R={l.split('|')[0]:dict(zip(COLS,map(int,l.split('|')[1].split()))) for l in T.split('\n')}
assert all(len(v)==8 for v in R.values())
