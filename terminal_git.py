S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ touch config.py

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git add .

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git commit -m "step 8 part 1 : 182"
[main 707021d] step 8 part 1 : 182
 1 file changed, 2 insertions(+)
 create mode 100644 config.py

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git switch -c promo-b-182
Switched to a new branch 'promo-b-182'

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (promo-b-182)
$ git switch main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git switch -c promo-a-182
Switched to a new branch 'promo-a-182'

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (promo-a-182)
$ git switch  main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git switch promo-a-182 
Switched to branch 'promo-a-182'

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (promo-a-182)
$ git add . 

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (promo-a-182)
$ git commit -m "step 8 part 2 in a :182"
[promo-a-182 cd91499] step 8 part 2 in a :182
 1 file changed, 1 insertion(+), 1 deletion(-)

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (promo-a-182)
$ git switch promo-b-182 
Switched to branch 'promo-b-182'

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (promo-b-182)
$ git add .

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (promo-b-182)
$ git commit -m "step 8 part 3 in b : 182"
[promo-b-182 18375fb] step 8 part 3 in b : 182
 1 file changed, 1 insertion(+), 1 deletion(-)

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (promo-b-182)
$ git switch main
Switched to branch 'main'
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git merge promo-a-182 
Updating 707021d..cd91499
Fast-forward
 config.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git merge promo-b
merge: promo-b - not something we can merge

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git merge promo-b-182 
Auto-merging config.py
CONFLICT (content): Merge conflict in config.py
Automatic merge failed; fix conflicts and then commit the result.

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main|MERGING)
$ git add . 

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main|MERGING)
$ git commit -m "step 8 part 4 :182"
[main 5dcf1f2] step 8 part 4 :182

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git push -u origin promo-a-182 
Enumerating objects: 7, done.
Counting objects: 100% (7/7), done.
Delta compression using up to 4 threads
Compressing objects: 100% (4/4), done.
Writing objects: 100% (6/6), 516 bytes | 516.00 KiB/s, done.
Total 6 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (2/2), completed with 1 local object.
remote:
remote: Create a pull request for 'promo-a-182' on GitHub by visiting:
remote:      https://github.com/amirmohammad-jahani/qa-182/pull/new/promo-a-182 
remote:
To https://github.com/amirmohammad-jahani/qa-182.git
 * [new branch]      promo-a-182 -> promo-a-182
branch 'promo-a-182' set up to track 'origin/promo-a-182'.

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git push -u origin promo-b-182
Enumerating objects: 5, done.
Counting objects: 100% (5/5), done.
Delta compression using up to 4 threads
Compressing objects: 100% (2/2), done.
Writing objects: 100% (3/3), 278 bytes | 278.00 KiB/s, done.
Total 3 (delta 1), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (1/1), completed with 1 local object.
remote:
remote: Create a pull request for 'promo-b-182' on GitHub by visiting:
remote:      https://github.com/amirmohammad-jahani/qa-182/pull/new/promo-b-182 
remote:
To https://github.com/amirmohammad-jahani/qa-182.git
 * [new branch]      promo-b-182 -> promo-b-182
branch 'promo-b-182' set up to track 'origin/promo-b-182'.

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git tag -a v1.2.0 -m "release 182"

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git add .

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git commit -m "step 9 part2 : 182"
[main fc64cc0] step 9 part2 : 182
 1 file changed, 1 insertion(+), 1 deletion(-)

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git tag -a v1.2.1 -m "fix: step 9 part 3 :182"

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$ git push -u origin --tags
Enumerating objects: 12, done.
Counting objects: 100% (12/12), done.
Delta compression using up to 4 threads
Compressing objects: 100% (6/6), done.
Writing objects: 100% (8/8), 824 bytes | 412.00 KiB/s, done.
Total 8 (delta 2), reused 0 (delta 0), pack-reused 0 (from 0)
remote: Resolving deltas: 100% (2/2), completed with 1 local object.
To https://github.com/amirmohammad-jahani/qa-182.git
 * [new tag]         v1.2.0 -> v1.2.0
 * [new tag]         v1.2.1 -> v1.2.1

S6-2@SITE6-2 UCRT64 ~/Desktop/New folder/qa-182 (main)
$