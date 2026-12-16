// LeetCode Bulk Solution Exporter for Leetcode-Solved-questions
// Usage:
//   1. Open https://leetcode.com in your browser (make sure you are logged in).
//   2. Open DevTools (F12 or Ctrl+Shift+I) -> Console tab.
//   3. Paste this entire file into the Console and press Enter.
//   4. Wait ~25 seconds for `leetcode_export.json` to automatically download,
//      then run: python scripts/import_solutions.py

(async () => {
  if (!location.hostname.endsWith('leetcode.com')) {
    alert('Please run this script on https://leetcode.com while logged in.');
    return;
  }

  const ENTRIES = [
  {
    "submissionId": 858251531,
    "frontendId": "1523",
    "title": "Count Odd Numbers in an Interval Range",
    "titleSlug": "count-odd-numbers-in-an-interval-range",
    "difficulty": "Easy"
  },
  {
    "submissionId": 858584591,
    "frontendId": "1491",
    "title": "Average Salary Excluding the Minimum and Maximum Salary",
    "titleSlug": "average-salary-excluding-the-minimum-and-maximum-salary",
    "difficulty": "Easy"
  },
  {
    "submissionId": 881927246,
    "frontendId": "1688",
    "title": "Count of Matches in Tournament",
    "titleSlug": "count-of-matches-in-tournament",
    "difficulty": "Easy"
  },
  {
    "submissionId": 858592544,
    "frontendId": "191",
    "title": "Number of 1 Bits",
    "titleSlug": "number-of-1-bits",
    "difficulty": "Easy"
  },
  {
    "submissionId": 858594109,
    "frontendId": "1281",
    "title": "Subtract the Product and Sum of Digits of an Integer",
    "titleSlug": "subtract-the-product-and-sum-of-digits-of-an-integer",
    "difficulty": "Easy"
  },
  {
    "submissionId": 859069248,
    "frontendId": "976",
    "title": "Largest Perimeter Triangle",
    "titleSlug": "largest-perimeter-triangle",
    "difficulty": "Easy"
  },
  {
    "submissionId": 859103731,
    "frontendId": "1779",
    "title": "Find Nearest Point That Has the Same X or Y Coordinate",
    "titleSlug": "find-nearest-point-that-has-the-same-x-or-y-coordinate",
    "difficulty": "Easy"
  },
  {
    "submissionId": 859644276,
    "frontendId": "1822",
    "title": "Sign of the Product of an Array",
    "titleSlug": "sign-of-the-product-of-an-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 859652916,
    "frontendId": "1502",
    "title": "Can Make Arithmetic Progression From Sequence",
    "titleSlug": "can-make-arithmetic-progression-from-sequence",
    "difficulty": "Easy"
  },
  {
    "submissionId": 859832412,
    "frontendId": "202",
    "title": "Happy Number",
    "titleSlug": "happy-number",
    "difficulty": "Easy"
  },
  {
    "submissionId": 860310862,
    "frontendId": "2418",
    "title": "Sort the People",
    "titleSlug": "sort-the-people",
    "difficulty": "Easy"
  },
  {
    "submissionId": 860612884,
    "frontendId": "1108",
    "title": "Defanging an IP Address",
    "titleSlug": "defanging-an-ip-address",
    "difficulty": "Easy"
  },
  {
    "submissionId": 860619296,
    "frontendId": "2011",
    "title": "Final Value of Variable After Performing Operations",
    "titleSlug": "final-value-of-variable-after-performing-operations",
    "difficulty": "Easy"
  },
  {
    "submissionId": 910379077,
    "frontendId": "771",
    "title": "Jewels and Stones",
    "titleSlug": "jewels-and-stones",
    "difficulty": "Easy"
  },
  {
    "submissionId": 861711635,
    "frontendId": "2114",
    "title": "Maximum Number of Words Found in Sentences",
    "titleSlug": "maximum-number-of-words-found-in-sentences",
    "difficulty": "Easy"
  },
  {
    "submissionId": 862204965,
    "frontendId": "1528",
    "title": "Shuffle String",
    "titleSlug": "shuffle-string",
    "difficulty": "Easy"
  },
  {
    "submissionId": 862217963,
    "frontendId": "1678",
    "title": "Goal Parser Interpretation",
    "titleSlug": "goal-parser-interpretation",
    "difficulty": "Easy"
  },
  {
    "submissionId": 862234483,
    "frontendId": "1910",
    "title": "Remove All Occurrences of a Substring",
    "titleSlug": "remove-all-occurrences-of-a-substring",
    "difficulty": "Medium"
  },
  {
    "submissionId": 862776937,
    "frontendId": "2325",
    "title": "Decode the Message",
    "titleSlug": "decode-the-message",
    "difficulty": "Easy"
  },
  {
    "submissionId": 863332386,
    "frontendId": "1773",
    "title": "Count Items Matching a Rule",
    "titleSlug": "count-items-matching-a-rule",
    "difficulty": "Easy"
  },
  {
    "submissionId": 863335302,
    "frontendId": "709",
    "title": "To Lower Case",
    "titleSlug": "to-lower-case",
    "difficulty": "Easy"
  },
  {
    "submissionId": 863354698,
    "frontendId": "557",
    "title": "Reverse Words in a String III",
    "titleSlug": "reverse-words-in-a-string-iii",
    "difficulty": "Easy"
  },
  {
    "submissionId": 863843783,
    "frontendId": "1832",
    "title": "Check if the Sentence Is Pangram",
    "titleSlug": "check-if-the-sentence-is-pangram",
    "difficulty": "Easy"
  },
  {
    "submissionId": 863892659,
    "frontendId": "537",
    "title": "Complex Number Multiplication",
    "titleSlug": "complex-number-multiplication",
    "difficulty": "Medium"
  },
  {
    "submissionId": 864377492,
    "frontendId": "1221",
    "title": "Split a String in Balanced Strings",
    "titleSlug": "split-a-string-in-balanced-strings",
    "difficulty": "Easy"
  },
  {
    "submissionId": 864836945,
    "frontendId": "125",
    "title": "Valid Palindrome",
    "titleSlug": "valid-palindrome",
    "difficulty": "Easy"
  },
  {
    "submissionId": 865382082,
    "frontendId": "804",
    "title": "Unique Morse Code Words",
    "titleSlug": "unique-morse-code-words",
    "difficulty": "Easy"
  },
  {
    "submissionId": 865906823,
    "frontendId": "1859",
    "title": "Sorting the Sentence",
    "titleSlug": "sorting-the-sentence",
    "difficulty": "Easy"
  },
  {
    "submissionId": 866460554,
    "frontendId": "1967",
    "title": "Number of Strings That Appear as Substrings in Word",
    "titleSlug": "number-of-strings-that-appear-as-substrings-in-word",
    "difficulty": "Easy"
  },
  {
    "submissionId": 867087738,
    "frontendId": "1704",
    "title": "Determine if String Halves Are Alike",
    "titleSlug": "determine-if-string-halves-are-alike",
    "difficulty": "Easy"
  },
  {
    "submissionId": 867612950,
    "frontendId": "1812",
    "title": "Determine Color of a Chessboard Square",
    "titleSlug": "determine-color-of-a-chessboard-square",
    "difficulty": "Easy"
  },
  {
    "submissionId": 867614650,
    "frontendId": "344",
    "title": "Reverse String",
    "titleSlug": "reverse-string",
    "difficulty": "Easy"
  },
  {
    "submissionId": 867625898,
    "frontendId": "1662",
    "title": "Check If Two String Arrays are Equivalent",
    "titleSlug": "check-if-two-string-arrays-are-equivalent",
    "difficulty": "Easy"
  },
  {
    "submissionId": 868175933,
    "frontendId": "2023",
    "title": "Number of Pairs of Strings With Concatenation Equal to Target",
    "titleSlug": "number-of-pairs-of-strings-with-concatenation-equal-to-target",
    "difficulty": "Medium"
  },
  {
    "submissionId": 868209532,
    "frontendId": "1451",
    "title": "Rearrange Words in a Sentence",
    "titleSlug": "rearrange-words-in-a-sentence",
    "difficulty": "Medium"
  },
  {
    "submissionId": 868654637,
    "frontendId": "1768",
    "title": "Merge Strings Alternately",
    "titleSlug": "merge-strings-alternately",
    "difficulty": "Easy"
  },
  {
    "submissionId": 868657523,
    "frontendId": "2278",
    "title": "Percentage of Letter in String",
    "titleSlug": "percentage-of-letter-in-string",
    "difficulty": "Easy"
  },
  {
    "submissionId": 869226778,
    "frontendId": "944",
    "title": "Delete Columns to Make Sorted",
    "titleSlug": "delete-columns-to-make-sorted",
    "difficulty": "Easy"
  },
  {
    "submissionId": 869862500,
    "frontendId": "412",
    "title": "Fizz Buzz",
    "titleSlug": "fizz-buzz",
    "difficulty": "Easy"
  },
  {
    "submissionId": 869885668,
    "frontendId": "1816",
    "title": "Truncate Sentence",
    "titleSlug": "truncate-sentence",
    "difficulty": "Easy"
  },
  {
    "submissionId": 869905147,
    "frontendId": "1047",
    "title": "Remove All Adjacent Duplicates In String",
    "titleSlug": "remove-all-adjacent-duplicates-in-string",
    "difficulty": "Easy"
  },
  {
    "submissionId": 870621871,
    "frontendId": "2185",
    "title": "Counting Words With a Given Prefix",
    "titleSlug": "counting-words-with-a-given-prefix",
    "difficulty": "Easy"
  },
  {
    "submissionId": 871358838,
    "frontendId": "2000",
    "title": "Reverse Prefix of Word",
    "titleSlug": "reverse-prefix-of-word",
    "difficulty": "Easy"
  },
  {
    "submissionId": 872088416,
    "frontendId": "2108",
    "title": "Find First Palindromic String in the Array",
    "titleSlug": "find-first-palindromic-string-in-the-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 911094016,
    "frontendId": "1941",
    "title": "Check if All Characters Have Equal Number of Occurrences",
    "titleSlug": "check-if-all-characters-have-equal-number-of-occurrences",
    "difficulty": "Easy"
  },
  {
    "submissionId": 873465363,
    "frontendId": "535",
    "title": "Encode and Decode TinyURL",
    "titleSlug": "encode-and-decode-tinyurl",
    "difficulty": "Medium"
  },
  {
    "submissionId": 874237162,
    "frontendId": "1078",
    "title": "Occurrences After Bigram",
    "titleSlug": "occurrences-after-bigram",
    "difficulty": "Easy"
  },
  {
    "submissionId": 874884363,
    "frontendId": "1507",
    "title": "Reformat Date",
    "titleSlug": "reformat-date",
    "difficulty": "Easy"
  },
  {
    "submissionId": 875568620,
    "frontendId": "434",
    "title": "Number of Segments in a String",
    "titleSlug": "number-of-segments-in-a-string",
    "difficulty": "Easy"
  },
  {
    "submissionId": 875569868,
    "frontendId": "58",
    "title": "Length of Last Word",
    "titleSlug": "length-of-last-word",
    "difficulty": "Easy"
  },
  {
    "submissionId": 876274105,
    "frontendId": "2469",
    "title": "Convert the Temperature",
    "titleSlug": "convert-the-temperature",
    "difficulty": "Easy"
  },
  {
    "submissionId": 876917814,
    "frontendId": "2235",
    "title": "Add Two Integers",
    "titleSlug": "add-two-integers",
    "difficulty": "Easy"
  },
  {
    "submissionId": 910398879,
    "frontendId": "1512",
    "title": "Number of Good Pairs",
    "titleSlug": "number-of-good-pairs",
    "difficulty": "Easy"
  },
  {
    "submissionId": 877549814,
    "frontendId": "2413",
    "title": "Smallest Even Multiple",
    "titleSlug": "smallest-even-multiple",
    "difficulty": "Easy"
  },
  {
    "submissionId": 878134923,
    "frontendId": "2520",
    "title": "Count the Digits That Divide a Number",
    "titleSlug": "count-the-digits-that-divide-a-number",
    "difficulty": "Easy"
  },
  {
    "submissionId": 878699062,
    "frontendId": "1929",
    "title": "Concatenation of Array",
    "titleSlug": "concatenation-of-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 879309579,
    "frontendId": "1431",
    "title": "Kids With the Greatest Number of Candies",
    "titleSlug": "kids-with-the-greatest-number-of-candies",
    "difficulty": "Easy"
  },
  {
    "submissionId": 879336500,
    "frontendId": "1365",
    "title": "How Many Numbers Are Smaller Than the Current Number",
    "titleSlug": "how-many-numbers-are-smaller-than-the-current-number",
    "difficulty": "Easy"
  },
  {
    "submissionId": 880072566,
    "frontendId": "66",
    "title": "Plus One",
    "titleSlug": "plus-one",
    "difficulty": "Easy"
  },
  {
    "submissionId": 880097825,
    "frontendId": "2079",
    "title": "Watering Plants",
    "titleSlug": "watering-plants",
    "difficulty": "Medium"
  },
  {
    "submissionId": 912665591,
    "frontendId": "2442",
    "title": "Count Number of Distinct Integers After Reverse Operations",
    "titleSlug": "count-number-of-distinct-integers-after-reverse-operations",
    "difficulty": "Medium"
  },
  {
    "submissionId": 880703126,
    "frontendId": "1480",
    "title": "Running Sum of 1d Array",
    "titleSlug": "running-sum-of-1d-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 881301583,
    "frontendId": "1287",
    "title": "Element Appearing More Than 25% In Sorted Array",
    "titleSlug": "element-appearing-more-than-25-in-sorted-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 881903530,
    "frontendId": "43",
    "title": "Multiply Strings",
    "titleSlug": "multiply-strings",
    "difficulty": "Medium"
  },
  {
    "submissionId": 881920974,
    "frontendId": "1389",
    "title": "Create Target Array in the Given Order",
    "titleSlug": "create-target-array-in-the-given-order",
    "difficulty": "Easy"
  },
  {
    "submissionId": 882667640,
    "frontendId": "2293",
    "title": "Min Max Game",
    "titleSlug": "min-max-game",
    "difficulty": "Easy"
  },
  {
    "submissionId": 883188065,
    "frontendId": "2221",
    "title": "Find Triangular Sum of an Array",
    "titleSlug": "find-triangular-sum-of-an-array",
    "difficulty": "Medium"
  },
  {
    "submissionId": 883198085,
    "frontendId": "657",
    "title": "Robot Return to Origin",
    "titleSlug": "robot-return-to-origin",
    "difficulty": "Easy"
  },
  {
    "submissionId": 883799653,
    "frontendId": "682",
    "title": "Baseball Game",
    "titleSlug": "baseball-game",
    "difficulty": "Easy"
  },
  {
    "submissionId": 912292706,
    "frontendId": "2154",
    "title": "Keep Multiplying Found Values by Two",
    "titleSlug": "keep-multiplying-found-values-by-two",
    "difficulty": "Easy"
  },
  {
    "submissionId": 884417416,
    "frontendId": "2138",
    "title": "Divide a String Into Groups of Size k",
    "titleSlug": "divide-a-string-into-groups-of-size-k",
    "difficulty": "Easy"
  },
  {
    "submissionId": 885204171,
    "frontendId": "2109",
    "title": "Adding Spaces to a String",
    "titleSlug": "adding-spaces-to-a-string",
    "difficulty": "Medium"
  },
  {
    "submissionId": 885776346,
    "frontendId": "2535",
    "title": "Difference Between Element Sum and Digit Sum of an Array",
    "titleSlug": "difference-between-element-sum-and-digit-sum-of-an-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 885796814,
    "frontendId": "258",
    "title": "Add Digits",
    "titleSlug": "add-digits",
    "difficulty": "Easy"
  },
  {
    "submissionId": 885802038,
    "frontendId": "1342",
    "title": "Number of Steps to Reduce a Number to Zero",
    "titleSlug": "number-of-steps-to-reduce-a-number-to-zero",
    "difficulty": "Easy"
  },
  {
    "submissionId": 885813637,
    "frontendId": "2169",
    "title": "Count Operations to Obtain Zero",
    "titleSlug": "count-operations-to-obtain-zero",
    "difficulty": "Easy"
  },
  {
    "submissionId": 886390638,
    "frontendId": "2177",
    "title": "Find Three Consecutive Integers That Sum to a Given Number",
    "titleSlug": "find-three-consecutive-integers-that-sum-to-a-given-number",
    "difficulty": "Medium"
  },
  {
    "submissionId": 886408932,
    "frontendId": "1344",
    "title": "Angle Between Hands of a Clock",
    "titleSlug": "angle-between-hands-of-a-clock",
    "difficulty": "Medium"
  },
  {
    "submissionId": 886424139,
    "frontendId": "595",
    "title": "Big Countries",
    "titleSlug": "big-countries",
    "difficulty": "Easy"
  },
  {
    "submissionId": 886425222,
    "frontendId": "1757",
    "title": "Recyclable and Low Fat Products",
    "titleSlug": "recyclable-and-low-fat-products",
    "difficulty": "Easy"
  },
  {
    "submissionId": 886428226,
    "frontendId": "584",
    "title": "Find Customer Referee",
    "titleSlug": "find-customer-referee",
    "difficulty": "Easy"
  },
  {
    "submissionId": 886432846,
    "frontendId": "183",
    "title": "Customers Who Never Order",
    "titleSlug": "customers-who-never-order",
    "difficulty": "Easy"
  },
  {
    "submissionId": 886882859,
    "frontendId": "1873",
    "title": "Calculate Special Bonus",
    "titleSlug": "calculate-special-bonus",
    "difficulty": "Easy"
  },
  {
    "submissionId": 886887644,
    "frontendId": "627",
    "title": "Swap Salary",
    "titleSlug": "swap-salary",
    "difficulty": "Easy"
  },
  {
    "submissionId": 886890405,
    "frontendId": "196",
    "title": "Delete Duplicate Emails",
    "titleSlug": "delete-duplicate-emails",
    "difficulty": "Easy"
  },
  {
    "submissionId": 887562378,
    "frontendId": "1667",
    "title": "Fix Names in a Table",
    "titleSlug": "fix-names-in-a-table",
    "difficulty": "Easy"
  },
  {
    "submissionId": 887573042,
    "frontendId": "1484",
    "title": "Group Sold Products By The Date",
    "titleSlug": "group-sold-products-by-the-date",
    "difficulty": "Easy"
  },
  {
    "submissionId": 887577055,
    "frontendId": "1527",
    "title": "Patients With a Condition",
    "titleSlug": "patients-with-a-condition",
    "difficulty": "Easy"
  },
  {
    "submissionId": 888148741,
    "frontendId": "1965",
    "title": "Employees With Missing Information",
    "titleSlug": "employees-with-missing-information",
    "difficulty": "Easy"
  },
  {
    "submissionId": 888153605,
    "frontendId": "1795",
    "title": "Rearrange Products Table",
    "titleSlug": "rearrange-products-table",
    "difficulty": "Easy"
  },
  {
    "submissionId": 888161990,
    "frontendId": "608",
    "title": "Tree Node",
    "titleSlug": "tree-node",
    "difficulty": "Medium"
  },
  {
    "submissionId": 888163581,
    "frontendId": "176",
    "title": "Second Highest Salary",
    "titleSlug": "second-highest-salary",
    "difficulty": "Medium"
  },
  {
    "submissionId": 888793832,
    "frontendId": "175",
    "title": "Combine Two Tables",
    "titleSlug": "combine-two-tables",
    "difficulty": "Easy"
  },
  {
    "submissionId": 888801053,
    "frontendId": "1581",
    "title": "Customer Who Visited but Did Not Make Any Transactions",
    "titleSlug": "customer-who-visited-but-did-not-make-any-transactions",
    "difficulty": "Easy"
  },
  {
    "submissionId": 888803287,
    "frontendId": "1148",
    "title": "Article Views I",
    "titleSlug": "article-views-i",
    "difficulty": "Easy"
  },
  {
    "submissionId": 889467494,
    "frontendId": "197",
    "title": "Rising Temperature",
    "titleSlug": "rising-temperature",
    "difficulty": "Easy"
  },
  {
    "submissionId": 889476216,
    "frontendId": "607",
    "title": "Sales Person",
    "titleSlug": "sales-person",
    "difficulty": "Easy"
  },
  {
    "submissionId": 890213720,
    "frontendId": "1141",
    "title": "User Activity for the Past 30 Days I",
    "titleSlug": "user-activity-for-the-past-30-days-i",
    "difficulty": "Easy"
  },
  {
    "submissionId": 890223679,
    "frontendId": "1693",
    "title": "Daily Leads and Partners",
    "titleSlug": "daily-leads-and-partners",
    "difficulty": "Easy"
  },
  {
    "submissionId": 890227739,
    "frontendId": "1729",
    "title": "Find Followers Count",
    "titleSlug": "find-followers-count",
    "difficulty": "Easy"
  },
  {
    "submissionId": 890730262,
    "frontendId": "586",
    "title": "Customer Placing the Largest Number of Orders",
    "titleSlug": "customer-placing-the-largest-number-of-orders",
    "difficulty": "Easy"
  },
  {
    "submissionId": 890732977,
    "frontendId": "511",
    "title": "Game Play Analysis I",
    "titleSlug": "game-play-analysis-i",
    "difficulty": "Easy"
  },
  {
    "submissionId": 890738613,
    "frontendId": "1890",
    "title": "The Latest Login in 2020",
    "titleSlug": "the-latest-login-in-2020",
    "difficulty": "Easy"
  },
  {
    "submissionId": 890740511,
    "frontendId": "1741",
    "title": "Find Total Time Spent by Each Employee",
    "titleSlug": "find-total-time-spent-by-each-employee",
    "difficulty": "Easy"
  },
  {
    "submissionId": 891354598,
    "frontendId": "1393",
    "title": "Capital Gain/Loss",
    "titleSlug": "capital-gainloss",
    "difficulty": "Medium"
  },
  {
    "submissionId": 891375411,
    "frontendId": "1158",
    "title": "Market Analysis I",
    "titleSlug": "market-analysis-i",
    "difficulty": "Medium"
  },
  {
    "submissionId": 891364069,
    "frontendId": "1407",
    "title": "Top Travellers",
    "titleSlug": "top-travellers",
    "difficulty": "Easy"
  },
  {
    "submissionId": 892223592,
    "frontendId": "182",
    "title": "Duplicate Emails",
    "titleSlug": "duplicate-emails",
    "difficulty": "Easy"
  },
  {
    "submissionId": 892227568,
    "frontendId": "1050",
    "title": "Actors and Directors Who Cooperated At Least Three Times",
    "titleSlug": "actors-and-directors-who-cooperated-at-least-three-times",
    "difficulty": "Easy"
  },
  {
    "submissionId": 892230614,
    "frontendId": "1587",
    "title": "Bank Account Summary II",
    "titleSlug": "bank-account-summary-ii",
    "difficulty": "Easy"
  },
  {
    "submissionId": 892234162,
    "frontendId": "1084",
    "title": "Sales Analysis III",
    "titleSlug": "sales-analysis-iii",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1335110828,
    "frontendId": "1071",
    "title": "Greatest Common Divisor of Strings",
    "titleSlug": "greatest-common-divisor-of-strings",
    "difficulty": "Easy"
  },
  {
    "submissionId": 892809241,
    "frontendId": "1455",
    "title": "Check If a Word Occurs As a Prefix of Any Word in a Sentence",
    "titleSlug": "check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence",
    "difficulty": "Easy"
  },
  {
    "submissionId": 893491423,
    "frontendId": "1408",
    "title": "String Matching in an Array",
    "titleSlug": "string-matching-in-an-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 894275863,
    "frontendId": "372",
    "title": "Super Pow",
    "titleSlug": "super-pow",
    "difficulty": "Medium"
  },
  {
    "submissionId": 894938304,
    "frontendId": "1470",
    "title": "Shuffle the Array",
    "titleSlug": "shuffle-the-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 895503786,
    "frontendId": "2160",
    "title": "Minimum Sum of Four Digit Number After Splitting Digits",
    "titleSlug": "minimum-sum-of-four-digit-number-after-splitting-digits",
    "difficulty": "Easy"
  },
  {
    "submissionId": 896172231,
    "frontendId": "1630",
    "title": "Arithmetic Subarrays",
    "titleSlug": "arithmetic-subarrays",
    "difficulty": "Medium"
  },
  {
    "submissionId": 896180701,
    "frontendId": "4",
    "title": "Median of Two Sorted Arrays",
    "titleSlug": "median-of-two-sorted-arrays",
    "difficulty": "Hard"
  },
  {
    "submissionId": 896728121,
    "frontendId": "49",
    "title": "Group Anagrams",
    "titleSlug": "group-anagrams",
    "difficulty": "Medium"
  },
  {
    "submissionId": 897401252,
    "frontendId": "1790",
    "title": "Check if One String Swap Can Make Strings Equal",
    "titleSlug": "check-if-one-string-swap-can-make-strings-equal",
    "difficulty": "Easy"
  },
  {
    "submissionId": 897427311,
    "frontendId": "75",
    "title": "Sort Colors",
    "titleSlug": "sort-colors",
    "difficulty": "Medium"
  },
  {
    "submissionId": 898121789,
    "frontendId": "589",
    "title": "N-ary Tree Preorder Traversal",
    "titleSlug": "n-ary-tree-preorder-traversal",
    "difficulty": "Easy"
  },
  {
    "submissionId": 898129231,
    "frontendId": "496",
    "title": "Next Greater Element I",
    "titleSlug": "next-greater-element-i",
    "difficulty": "Easy"
  },
  {
    "submissionId": 898132730,
    "frontendId": "1232",
    "title": "Check If It Is a Straight Line",
    "titleSlug": "check-if-it-is-a-straight-line",
    "difficulty": "Easy"
  },
  {
    "submissionId": 898139011,
    "frontendId": "1913",
    "title": "Maximum Product Difference Between Two Pairs",
    "titleSlug": "maximum-product-difference-between-two-pairs",
    "difficulty": "Easy"
  },
  {
    "submissionId": 898146514,
    "frontendId": "1877",
    "title": "Minimize Maximum Pair Sum in Array",
    "titleSlug": "minimize-maximum-pair-sum-in-array",
    "difficulty": "Medium"
  },
  {
    "submissionId": 898743376,
    "frontendId": "1588",
    "title": "Sum of All Odd Length Subarrays",
    "titleSlug": "sum-of-all-odd-length-subarrays",
    "difficulty": "Easy"
  },
  {
    "submissionId": 898754807,
    "frontendId": "283",
    "title": "Move Zeroes",
    "titleSlug": "move-zeroes",
    "difficulty": "Easy"
  },
  {
    "submissionId": 898757547,
    "frontendId": "1672",
    "title": "Richest Customer Wealth",
    "titleSlug": "richest-customer-wealth",
    "difficulty": "Easy"
  },
  {
    "submissionId": 899251689,
    "frontendId": "1572",
    "title": "Matrix Diagonal Sum",
    "titleSlug": "matrix-diagonal-sum",
    "difficulty": "Easy"
  },
  {
    "submissionId": 899342843,
    "frontendId": "566",
    "title": "Reshape the Matrix",
    "titleSlug": "reshape-the-matrix",
    "difficulty": "Easy"
  },
  {
    "submissionId": 899350797,
    "frontendId": "67",
    "title": "Add Binary",
    "titleSlug": "add-binary",
    "difficulty": "Easy"
  },
  {
    "submissionId": 899354947,
    "frontendId": "989",
    "title": "Add to Array-Form of Integer",
    "titleSlug": "add-to-array-form-of-integer",
    "difficulty": "Easy"
  },
  {
    "submissionId": 912638069,
    "frontendId": "389",
    "title": "Find the Difference",
    "titleSlug": "find-the-difference",
    "difficulty": "Easy"
  },
  {
    "submissionId": 901075012,
    "frontendId": "1290",
    "title": "Convert Binary Number in a Linked List to Integer",
    "titleSlug": "convert-binary-number-in-a-linked-list-to-integer",
    "difficulty": "Easy"
  },
  {
    "submissionId": 901194505,
    "frontendId": "876",
    "title": "Middle of the Linked List",
    "titleSlug": "middle-of-the-linked-list",
    "difficulty": "Easy"
  },
  {
    "submissionId": 901198230,
    "frontendId": "104",
    "title": "Maximum Depth of Binary Tree",
    "titleSlug": "maximum-depth-of-binary-tree",
    "difficulty": "Easy"
  },
  {
    "submissionId": 901199853,
    "frontendId": "404",
    "title": "Sum of Left Leaves",
    "titleSlug": "sum-of-left-leaves",
    "difficulty": "Easy"
  },
  {
    "submissionId": 901481757,
    "frontendId": "1356",
    "title": "Sort Integers by The Number of 1 Bits",
    "titleSlug": "sort-integers-by-the-number-of-1-bits",
    "difficulty": "Easy"
  },
  {
    "submissionId": 901492179,
    "frontendId": "242",
    "title": "Valid Anagram",
    "titleSlug": "valid-anagram",
    "difficulty": "Easy"
  },
  {
    "submissionId": 901496430,
    "frontendId": "217",
    "title": "Contains Duplicate",
    "titleSlug": "contains-duplicate",
    "difficulty": "Easy"
  },
  {
    "submissionId": 903029692,
    "frontendId": "9",
    "title": "Palindrome Number",
    "titleSlug": "palindrome-number",
    "difficulty": "Easy"
  },
  {
    "submissionId": 903053404,
    "frontendId": "728",
    "title": "Self Dividing Numbers",
    "titleSlug": "self-dividing-numbers",
    "difficulty": "Easy"
  },
  {
    "submissionId": 904055262,
    "frontendId": "2006",
    "title": "Count Number of Pairs With Absolute Difference K",
    "titleSlug": "count-number-of-pairs-with-absolute-difference-k",
    "difficulty": "Easy"
  },
  {
    "submissionId": 904872688,
    "frontendId": "189",
    "title": "Rotate Array",
    "titleSlug": "rotate-array",
    "difficulty": "Medium"
  },
  {
    "submissionId": 906693586,
    "frontendId": "237",
    "title": "Delete Node in a Linked List",
    "titleSlug": "delete-node-in-a-linked-list",
    "difficulty": "Medium"
  },
  {
    "submissionId": 907271921,
    "frontendId": "1780",
    "title": "Check if Number is a Sum of Powers of Three",
    "titleSlug": "check-if-number-is-a-sum-of-powers-of-three",
    "difficulty": "Medium"
  },
  {
    "submissionId": 907278806,
    "frontendId": "1492",
    "title": "The kth Factor of n",
    "titleSlug": "the-kth-factor-of-n",
    "difficulty": "Medium"
  },
  {
    "submissionId": 907910870,
    "frontendId": "2460",
    "title": "Apply Operations to an Array",
    "titleSlug": "apply-operations-to-an-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 912656635,
    "frontendId": "1",
    "title": "Two Sum",
    "titleSlug": "two-sum",
    "difficulty": "Easy"
  },
  {
    "submissionId": 908521612,
    "frontendId": "28",
    "title": "Find the Index of the First Occurrence in a String",
    "titleSlug": "find-the-index-of-the-first-occurrence-in-a-string",
    "difficulty": "Easy"
  },
  {
    "submissionId": 911097357,
    "frontendId": "1748",
    "title": "Sum of Unique Elements",
    "titleSlug": "sum-of-unique-elements",
    "difficulty": "Easy"
  },
  {
    "submissionId": 909099945,
    "frontendId": "229",
    "title": "Majority Element II",
    "titleSlug": "majority-element-ii",
    "difficulty": "Medium"
  },
  {
    "submissionId": 911592076,
    "frontendId": "961",
    "title": "N-Repeated Element in Size 2N Array",
    "titleSlug": "n-repeated-element-in-size-2n-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 912305570,
    "frontendId": "169",
    "title": "Majority Element",
    "titleSlug": "majority-element",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1354268249,
    "frontendId": "1207",
    "title": "Unique Number of Occurrences",
    "titleSlug": "unique-number-of-occurrences",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1353143784,
    "frontendId": "2215",
    "title": "Find the Difference of Two Arrays",
    "titleSlug": "find-the-difference-of-two-arrays",
    "difficulty": "Easy"
  },
  {
    "submissionId": 911615189,
    "frontendId": "2341",
    "title": "Maximum Number of Pairs in Array",
    "titleSlug": "maximum-number-of-pairs-in-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 911628369,
    "frontendId": "2351",
    "title": "First Letter to Appear Twice",
    "titleSlug": "first-letter-to-appear-twice",
    "difficulty": "Easy"
  },
  {
    "submissionId": 913067830,
    "frontendId": "2032",
    "title": "Two Out of Three",
    "titleSlug": "two-out-of-three",
    "difficulty": "Easy"
  },
  {
    "submissionId": 914055368,
    "frontendId": "349",
    "title": "Intersection of Two Arrays",
    "titleSlug": "intersection-of-two-arrays",
    "difficulty": "Easy"
  },
  {
    "submissionId": 914165859,
    "frontendId": "2085",
    "title": "Count Common Words With One Occurrence",
    "titleSlug": "count-common-words-with-one-occurrence",
    "difficulty": "Easy"
  },
  {
    "submissionId": 914173416,
    "frontendId": "1636",
    "title": "Sort Array by Increasing Frequency",
    "titleSlug": "sort-array-by-increasing-frequency",
    "difficulty": "Easy"
  },
  {
    "submissionId": 914181480,
    "frontendId": "451",
    "title": "Sort Characters By Frequency",
    "titleSlug": "sort-characters-by-frequency",
    "difficulty": "Medium"
  },
  {
    "submissionId": 914795634,
    "frontendId": "2248",
    "title": "Intersection of Multiple Arrays",
    "titleSlug": "intersection-of-multiple-arrays",
    "difficulty": "Easy"
  },
  {
    "submissionId": 914824152,
    "frontendId": "2441",
    "title": "Largest Positive Integer That Exists With Its Negative",
    "titleSlug": "largest-positive-integer-that-exists-with-its-negative",
    "difficulty": "Easy"
  },
  {
    "submissionId": 915471758,
    "frontendId": "1347",
    "title": "Minimum Number of Steps to Make Two Strings Anagram",
    "titleSlug": "minimum-number-of-steps-to-make-two-strings-anagram",
    "difficulty": "Medium"
  },
  {
    "submissionId": 916156230,
    "frontendId": "442",
    "title": "Find All Duplicates in an Array",
    "titleSlug": "find-all-duplicates-in-an-array",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1341080133,
    "frontendId": "443",
    "title": "String Compression",
    "titleSlug": "string-compression",
    "difficulty": "Medium"
  },
  {
    "submissionId": 916723697,
    "frontendId": "1539",
    "title": "Kth Missing Positive Number",
    "titleSlug": "kth-missing-positive-number",
    "difficulty": "Easy"
  },
  {
    "submissionId": 917331881,
    "frontendId": "1726",
    "title": "Tuple with Same Product",
    "titleSlug": "tuple-with-same-product",
    "difficulty": "Medium"
  },
  {
    "submissionId": 918555438,
    "frontendId": "2225",
    "title": "Find Players With Zero or One Losses",
    "titleSlug": "find-players-with-zero-or-one-losses",
    "difficulty": "Medium"
  },
  {
    "submissionId": 919273951,
    "frontendId": "2150",
    "title": "Find All Lonely Numbers in the Array",
    "titleSlug": "find-all-lonely-numbers-in-the-array",
    "difficulty": "Medium"
  },
  {
    "submissionId": 919317617,
    "frontendId": "2491",
    "title": "Divide Players Into Teams of Equal Skill",
    "titleSlug": "divide-players-into-teams-of-equal-skill",
    "difficulty": "Medium"
  },
  {
    "submissionId": 919957464,
    "frontendId": "1781",
    "title": "Sum of Beauty of All Substrings",
    "titleSlug": "sum-of-beauty-of-all-substrings",
    "difficulty": "Medium"
  },
  {
    "submissionId": 919977334,
    "frontendId": "2295",
    "title": "Replace Elements in an Array",
    "titleSlug": "replace-elements-in-an-array",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1346466161,
    "frontendId": "1679",
    "title": "Max Number of K-Sum Pairs",
    "titleSlug": "max-number-of-k-sum-pairs",
    "difficulty": "Medium"
  },
  {
    "submissionId": 921142908,
    "frontendId": "41",
    "title": "First Missing Positive",
    "titleSlug": "first-missing-positive",
    "difficulty": "Hard"
  },
  {
    "submissionId": 921686862,
    "frontendId": "1497",
    "title": "Check If Array Pairs Are Divisible by k",
    "titleSlug": "check-if-array-pairs-are-divisible-by-k",
    "difficulty": "Medium"
  },
  {
    "submissionId": 923500795,
    "frontendId": "1814",
    "title": "Count Nice Pairs in an Array",
    "titleSlug": "count-nice-pairs-in-an-array",
    "difficulty": "Medium"
  },
  {
    "submissionId": 924336755,
    "frontendId": "599",
    "title": "Minimum Index Sum of Two Lists",
    "titleSlug": "minimum-index-sum-of-two-lists",
    "difficulty": "Easy"
  },
  {
    "submissionId": 925469074,
    "frontendId": "1614",
    "title": "Maximum Nesting Depth of the Parentheses",
    "titleSlug": "maximum-nesting-depth-of-the-parentheses",
    "difficulty": "Easy"
  },
  {
    "submissionId": 926087139,
    "frontendId": "1475",
    "title": "Final Prices With a Special Discount in a Shop",
    "titleSlug": "final-prices-with-a-special-discount-in-a-shop",
    "difficulty": "Easy"
  },
  {
    "submissionId": 927124192,
    "frontendId": "1544",
    "title": "Make The String Great",
    "titleSlug": "make-the-string-great",
    "difficulty": "Easy"
  },
  {
    "submissionId": 927133138,
    "frontendId": "844",
    "title": "Backspace String Compare",
    "titleSlug": "backspace-string-compare",
    "difficulty": "Easy"
  },
  {
    "submissionId": 927141770,
    "frontendId": "20",
    "title": "Valid Parentheses",
    "titleSlug": "valid-parentheses",
    "difficulty": "Easy"
  },
  {
    "submissionId": 928360365,
    "frontendId": "921",
    "title": "Minimum Add to Make Parentheses Valid",
    "titleSlug": "minimum-add-to-make-parentheses-valid",
    "difficulty": "Medium"
  },
  {
    "submissionId": 928425128,
    "frontendId": "1441",
    "title": "Build an Array With Stack Operations",
    "titleSlug": "build-an-array-with-stack-operations",
    "difficulty": "Medium"
  },
  {
    "submissionId": 928913548,
    "frontendId": "946",
    "title": "Validate Stack Sequences",
    "titleSlug": "validate-stack-sequences",
    "difficulty": "Medium"
  },
  {
    "submissionId": 928976780,
    "frontendId": "739",
    "title": "Daily Temperatures",
    "titleSlug": "daily-temperatures",
    "difficulty": "Medium"
  },
  {
    "submissionId": 929556240,
    "frontendId": "1190",
    "title": "Reverse Substrings Between Each Pair of Parentheses",
    "titleSlug": "reverse-substrings-between-each-pair-of-parentheses",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1355286969,
    "frontendId": "2390",
    "title": "Removing Stars From a String",
    "titleSlug": "removing-stars-from-a-string",
    "difficulty": "Medium"
  },
  {
    "submissionId": 930666709,
    "frontendId": "1081",
    "title": "Smallest Subsequence of Distinct Characters",
    "titleSlug": "smallest-subsequence-of-distinct-characters",
    "difficulty": "Medium"
  },
  {
    "submissionId": 930669318,
    "frontendId": "316",
    "title": "Remove Duplicate Letters",
    "titleSlug": "remove-duplicate-letters",
    "difficulty": "Medium"
  },
  {
    "submissionId": 931398793,
    "frontendId": "962",
    "title": "Maximum Width Ramp",
    "titleSlug": "maximum-width-ramp",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1317802814,
    "frontendId": "1550",
    "title": "Three Consecutive Odds",
    "titleSlug": "three-consecutive-odds",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1318565004,
    "frontendId": "350",
    "title": "Intersection of Two Arrays II",
    "titleSlug": "intersection-of-two-arrays-ii",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1319444957,
    "frontendId": "2582",
    "title": "Pass the Pillow",
    "titleSlug": "pass-the-pillow",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1320620357,
    "frontendId": "1518",
    "title": "Water Bottles",
    "titleSlug": "water-bottles",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1320655859,
    "frontendId": "1598",
    "title": "Crawler Log Folder",
    "titleSlug": "crawler-log-folder",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1325137105,
    "frontendId": "1717",
    "title": "Maximum Score From Removing Substrings",
    "titleSlug": "maximum-score-from-removing-substrings",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1337084605,
    "frontendId": "605",
    "title": "Can Place Flowers",
    "titleSlug": "can-place-flowers",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1338378097,
    "frontendId": "151",
    "title": "Reverse Words in a String",
    "titleSlug": "reverse-words-in-a-string",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1339208884,
    "frontendId": "238",
    "title": "Product of Array Except Self",
    "titleSlug": "product-of-array-except-self",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1339335814,
    "frontendId": "334",
    "title": "Increasing Triplet Subsequence",
    "titleSlug": "increasing-triplet-subsequence",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1340940435,
    "frontendId": "345",
    "title": "Reverse Vowels of a String",
    "titleSlug": "reverse-vowels-of-a-string",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1341675205,
    "frontendId": "11",
    "title": "Container With Most Water",
    "titleSlug": "container-with-most-water",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1344036831,
    "frontendId": "392",
    "title": "Is Subsequence",
    "titleSlug": "is-subsequence",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1347741120,
    "frontendId": "643",
    "title": "Maximum Average Subarray I",
    "titleSlug": "maximum-average-subarray-i",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1348775488,
    "frontendId": "1456",
    "title": "Maximum Number of Vowels in a Substring of Given Length",
    "titleSlug": "maximum-number-of-vowels-in-a-substring-of-given-length",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1350850236,
    "frontendId": "1004",
    "title": "Max Consecutive Ones III",
    "titleSlug": "max-consecutive-ones-iii",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1350929158,
    "frontendId": "1493",
    "title": "Longest Subarray of 1's After Deleting One Element",
    "titleSlug": "longest-subarray-of-1s-after-deleting-one-element",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1352168090,
    "frontendId": "1732",
    "title": "Find the Highest Altitude",
    "titleSlug": "find-the-highest-altitude",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1352309903,
    "frontendId": "724",
    "title": "Find Pivot Index",
    "titleSlug": "find-pivot-index",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1353266705,
    "frontendId": "1991",
    "title": "Find the Middle Index in Array",
    "titleSlug": "find-the-middle-index-in-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1354247408,
    "frontendId": "2352",
    "title": "Equal Row and Column Pairs",
    "titleSlug": "equal-row-and-column-pairs",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1355276949,
    "frontendId": "1657",
    "title": "Determine if Two Strings Are Close",
    "titleSlug": "determine-if-two-strings-are-close",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1356820715,
    "frontendId": "735",
    "title": "Asteroid Collision",
    "titleSlug": "asteroid-collision",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1357488324,
    "frontendId": "394",
    "title": "Decode String",
    "titleSlug": "decode-string",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1360478509,
    "frontendId": "2678",
    "title": "Number of Senior Citizens",
    "titleSlug": "number-of-senior-citizens",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1366701408,
    "frontendId": "933",
    "title": "Number of Recent Calls",
    "titleSlug": "number-of-recent-calls",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1369842436,
    "frontendId": "2239",
    "title": "Find Closest Number to Zero",
    "titleSlug": "find-closest-number-to-zero",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1369861770,
    "frontendId": "13",
    "title": "Roman to Integer",
    "titleSlug": "roman-to-integer",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1373200322,
    "frontendId": "84",
    "title": "Largest Rectangle in Histogram",
    "titleSlug": "largest-rectangle-in-histogram",
    "difficulty": "Hard"
  },
  {
    "submissionId": 1374566424,
    "frontendId": "85",
    "title": "Maximal Rectangle",
    "titleSlug": "maximal-rectangle",
    "difficulty": "Hard"
  },
  {
    "submissionId": 1375670084,
    "frontendId": "42",
    "title": "Trapping Rain Water",
    "titleSlug": "trapping-rain-water",
    "difficulty": "Hard"
  },
  {
    "submissionId": 1384004068,
    "frontendId": "155",
    "title": "Min Stack",
    "titleSlug": "min-stack",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1392394897,
    "frontendId": "232",
    "title": "Implement Queue using Stacks",
    "titleSlug": "implement-queue-using-stacks",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1393159658,
    "frontendId": "225",
    "title": "Implement Stack using Queues",
    "titleSlug": "implement-stack-using-queues",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1393179433,
    "frontendId": "387",
    "title": "First Unique Character in a String",
    "titleSlug": "first-unique-character-in-a-string",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1394553181,
    "frontendId": "1700",
    "title": "Number of Students Unable to Eat Lunch",
    "titleSlug": "number-of-students-unable-to-eat-lunch",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1395335048,
    "frontendId": "2073",
    "title": "Time Needed to Buy Tickets",
    "titleSlug": "time-needed-to-buy-tickets",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1395389642,
    "frontendId": "950",
    "title": "Reveal Cards In Increasing Order",
    "titleSlug": "reveal-cards-in-increasing-order",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1397250479,
    "frontendId": "649",
    "title": "Dota2 Senate",
    "titleSlug": "dota2-senate",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1403871077,
    "frontendId": "2974",
    "title": "Minimum Number Game",
    "titleSlug": "minimum-number-game",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1403902291,
    "frontendId": "1464",
    "title": "Maximum Product of Two Elements in an Array",
    "titleSlug": "maximum-product-of-two-elements-in-an-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 2163999413,
    "frontendId": "56",
    "title": "Merge Intervals",
    "titleSlug": "merge-intervals",
    "difficulty": "Medium"
  },
  {
    "submissionId": 2163884906,
    "frontendId": "14",
    "title": "Longest Common Prefix",
    "titleSlug": "longest-common-prefix",
    "difficulty": "Easy"
  },
  {
    "submissionId": 2035979055,
    "frontendId": "3612",
    "title": "Process String with Special Operations I",
    "titleSlug": "process-string-with-special-operations-i",
    "difficulty": "Medium"
  },
  {
    "submissionId": 2022894161,
    "frontendId": "680",
    "title": "Valid Palindrome II",
    "titleSlug": "valid-palindrome-ii",
    "difficulty": "Easy"
  },
  {
    "submissionId": 2022851464,
    "frontendId": "3",
    "title": "Longest Substring Without Repeating Characters",
    "titleSlug": "longest-substring-without-repeating-characters",
    "difficulty": "Medium"
  },
  {
    "submissionId": 2021084620,
    "frontendId": "692",
    "title": "Top K Frequent Words",
    "titleSlug": "top-k-frequent-words",
    "difficulty": "Medium"
  },
  {
    "submissionId": 2021062865,
    "frontendId": "347",
    "title": "Top K Frequent Elements",
    "titleSlug": "top-k-frequent-elements",
    "difficulty": "Medium"
  },
  {
    "submissionId": 2021044549,
    "frontendId": "219",
    "title": "Contains Duplicate II",
    "titleSlug": "contains-duplicate-ii",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1973436595,
    "frontendId": "80",
    "title": "Remove Duplicates from Sorted Array II",
    "titleSlug": "remove-duplicates-from-sorted-array-ii",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1973402084,
    "frontendId": "26",
    "title": "Remove Duplicates from Sorted Array",
    "titleSlug": "remove-duplicates-from-sorted-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1972463547,
    "frontendId": "27",
    "title": "Remove Element",
    "titleSlug": "remove-element",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1972438087,
    "frontendId": "88",
    "title": "Merge Sorted Array",
    "titleSlug": "merge-sorted-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1972414512,
    "frontendId": "3232",
    "title": "Find if Digit Game Can Be Won",
    "titleSlug": "find-if-digit-game-can-be-won",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1972410154,
    "frontendId": "2769",
    "title": "Find the Maximum Achievable Number",
    "titleSlug": "find-the-maximum-achievable-number",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1972406747,
    "frontendId": "977",
    "title": "Squares of a Sorted Array",
    "titleSlug": "squares-of-a-sorted-array",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1972404683,
    "frontendId": "2942",
    "title": "Find Words Containing Character",
    "titleSlug": "find-words-containing-character",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1972396087,
    "frontendId": "3024",
    "title": "Type of Triangle",
    "titleSlug": "type-of-triangle",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1972389745,
    "frontendId": "3019",
    "title": "Number of Changing Keys",
    "titleSlug": "number-of-changing-keys",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1972383805,
    "frontendId": "2894",
    "title": "Divisible and Non-divisible Sums Difference",
    "titleSlug": "divisible-and-non-divisible-sums-difference",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1972374325,
    "frontendId": "2652",
    "title": "Sum Multiples",
    "titleSlug": "sum-multiples",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1972365742,
    "frontendId": "2798",
    "title": "Number of Employees Who Met the Target",
    "titleSlug": "number-of-employees-who-met-the-target",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1556938972,
    "frontendId": "585",
    "title": "Investments in 2016",
    "titleSlug": "investments-in-2016",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1555864779,
    "frontendId": "602",
    "title": "Friend Requests II: Who Has the Most Friends",
    "titleSlug": "friend-requests-ii-who-has-the-most-friends",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1554947073,
    "frontendId": "1341",
    "title": "Movie Rating",
    "titleSlug": "movie-rating",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1553671237,
    "frontendId": "1327",
    "title": "List the Products Ordered in a Period",
    "titleSlug": "list-the-products-ordered-in-a-period",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1543847216,
    "frontendId": "1907",
    "title": "Count Salary Categories",
    "titleSlug": "count-salary-categories",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1543837828,
    "frontendId": "1517",
    "title": "Find Users With Valid E-Mails",
    "titleSlug": "find-users-with-valid-e-mails",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1539038875,
    "frontendId": "185",
    "title": "Department Top Three Salaries",
    "titleSlug": "department-top-three-salaries",
    "difficulty": "Hard"
  },
  {
    "submissionId": 1539022052,
    "frontendId": "1978",
    "title": "Employees Whose Manager Left the Company",
    "titleSlug": "employees-whose-manager-left-the-company",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1538045127,
    "frontendId": "1164",
    "title": "Product Price at a Given Date",
    "titleSlug": "product-price-at-a-given-date",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1537995382,
    "frontendId": "180",
    "title": "Consecutive Numbers",
    "titleSlug": "consecutive-numbers",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1536834339,
    "frontendId": "610",
    "title": "Triangle Judgement",
    "titleSlug": "triangle-judgement",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1536828448,
    "frontendId": "1789",
    "title": "Primary Department for Each Employee",
    "titleSlug": "primary-department-for-each-employee",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1535694381,
    "frontendId": "1731",
    "title": "The Number of Employees Which Report to Each Employee",
    "titleSlug": "the-number-of-employees-which-report-to-each-employee",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1534633886,
    "frontendId": "1045",
    "title": "Customers Who Bought All Products",
    "titleSlug": "customers-who-bought-all-products",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1534575503,
    "frontendId": "619",
    "title": "Biggest Single Number",
    "titleSlug": "biggest-single-number",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1533543140,
    "frontendId": "596",
    "title": "Classes With at Least 5 Students",
    "titleSlug": "classes-with-at-least-5-students",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1532607663,
    "frontendId": "1070",
    "title": "Product Sales Analysis III",
    "titleSlug": "product-sales-analysis-iii",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1531068412,
    "frontendId": "2356",
    "title": "Number of Unique Subjects Taught by Each Teacher",
    "titleSlug": "number-of-unique-subjects-taught-by-each-teacher",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1529933121,
    "frontendId": "550",
    "title": "Game Play Analysis IV",
    "titleSlug": "game-play-analysis-iv",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1528812774,
    "frontendId": "1174",
    "title": "Immediate Food Delivery II",
    "titleSlug": "immediate-food-delivery-ii",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1527324508,
    "frontendId": "1193",
    "title": "Monthly Transactions I",
    "titleSlug": "monthly-transactions-i",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1527272581,
    "frontendId": "1211",
    "title": "Queries Quality and Percentage",
    "titleSlug": "queries-quality-and-percentage",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1525158726,
    "frontendId": "1633",
    "title": "Percentage of Users Attended a Contest",
    "titleSlug": "percentage-of-users-attended-a-contest",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1525140620,
    "frontendId": "1075",
    "title": "Project Employees I",
    "titleSlug": "project-employees-i",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1524180978,
    "frontendId": "1251",
    "title": "Average Selling Price",
    "titleSlug": "average-selling-price",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1524143045,
    "frontendId": "620",
    "title": "Not Boring Movies",
    "titleSlug": "not-boring-movies",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1522882542,
    "frontendId": "570",
    "title": "Managers with at Least 5 Direct Reports",
    "titleSlug": "managers-with-at-least-5-direct-reports",
    "difficulty": "Medium"
  },
  {
    "submissionId": 1522871418,
    "frontendId": "1280",
    "title": "Students and Examinations",
    "titleSlug": "students-and-examinations",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1495509738,
    "frontendId": "577",
    "title": "Employee Bonus",
    "titleSlug": "employee-bonus",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1494949625,
    "frontendId": "1661",
    "title": "Average Time of Process per Machine",
    "titleSlug": "average-time-of-process-per-machine",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1489982095,
    "frontendId": "1068",
    "title": "Product Sales Analysis I",
    "titleSlug": "product-sales-analysis-i",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1488719622,
    "frontendId": "1378",
    "title": "Replace Employee ID With The Unique Identifier",
    "titleSlug": "replace-employee-id-with-the-unique-identifier",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1488689415,
    "frontendId": "1683",
    "title": "Invalid Tweets",
    "titleSlug": "invalid-tweets",
    "difficulty": "Easy"
  },
  {
    "submissionId": 1445979072,
    "frontendId": "1934",
    "title": "Confirmation Rate",
    "titleSlug": "confirmation-rate",
    "difficulty": "Medium"
  }
];

  function getCsrfToken() {
    const match = document.cookie.match(/(?:^|;\s*)csrftoken=([^;]+)/);
    return match ? decodeURIComponent(match[1]) : '';
  }

  async function graphqlRequest(operationName, query, variables, retries = 3) {
    for (let attempt = 1; attempt <= retries; attempt++) {
      const res = await fetch('/graphql/', {
        method: 'POST',
        credentials: 'same-origin',
        headers: {
          'Content-Type': 'application/json',
          'x-csrftoken': getCsrfToken(),
        },
        body: JSON.stringify({ operationName, query, variables }),
      });

      if (res.status === 429 || res.status >= 500) {
        const waitMs = 1200 * attempt;
        console.warn(`[LeetCode Export] HTTP ${res.status}, retrying in ${waitMs}ms...`);
        await new Promise((r) => setTimeout(r, waitMs));
        continue;
      }

      if (!res.ok) {
        throw new Error(`HTTP ${res.status}: ${res.statusText}`);
      }
      return await res.json();
    }
    throw new Error(`Failed ${operationName} after ${retries} attempts`);
  }

  // Build floating progress UI on the page
  const existingBox = document.getElementById('lc-export-overlay');
  if (existingBox) existingBox.remove();

  const overlay = document.createElement('div');
  overlay.id = 'lc-export-overlay';
  Object.assign(overlay.style, {
    position: 'fixed',
    right: '20px',
    bottom: '20px',
    zIndex: '2147483647',
    width: '340px',
    padding: '16px',
    borderRadius: '12px',
    background: '#1e1e2e',
    color: '#cdd6f4',
    fontFamily: 'system-ui, -apple-system, sans-serif',
    fontSize: '13px',
    boxShadow: '0 10px 30px rgba(0,0,0,0.45)',
    border: '1px solid #45475a',
  });

  const titleEl = document.createElement('div');
  titleEl.style.fontWeight = '700';
  titleEl.style.marginBottom = '8px';
  titleEl.style.fontSize = '14px';
  titleEl.textContent = 'Exporting LeetCode Solutions...';

  const statusEl = document.createElement('div');
  statusEl.style.marginBottom = '10px';
  statusEl.style.color = '#a6adc8';
  statusEl.textContent = 'Checking login status...';

  const progressEl = document.createElement('progress');
  progressEl.max = ENTRIES.length;
  progressEl.value = 0;
  progressEl.style.width = '100%';
  progressEl.style.height = '10px';

  overlay.append(titleEl, statusEl, progressEl);
  document.body.appendChild(overlay);

  // 1. Verify signed-in state
  const authData = await graphqlRequest(
    'globalData',
    `query globalData { userStatus { username isSignedIn } }`,
    {}
  );
  const userStatus = authData?.data?.userStatus;
  if (!userStatus?.isSignedIn) {
    titleEl.textContent = 'Not Logged In';
    statusEl.textContent = 'Please sign in to LeetCode first, then run this script again.';
    statusEl.style.color = '#f38ba8';
    return;
  }

  console.log(`[LeetCode Export] Signed in as ${userStatus.username}`);

  // Also check recent 20 accepted submissions in case any new problems were solved recently
  const seenSubIds = new Set(ENTRIES.map((e) => Number(e.submissionId)));
  const seenFrontIds = new Set(ENTRIES.map((e) => String(e.frontendId)).filter(Boolean));

  try {
    const recentRes = await graphqlRequest(
      'recentAcSubmissions',
      `query recentAcSubmissions($username: String!, $limit: Int!) {
        recentAcSubmissionList(username: $username, limit: $limit) {
          id
          title
          titleSlug
          timestamp
        }
      }`,
      { username: userStatus.username, limit: 20 }
    );
    const recentList = recentRes?.data?.recentAcSubmissionList || [];
    for (const item of recentList) {
      const sid = Number(item.id);
      if (sid && !seenSubIds.has(sid)) {
        seenSubIds.add(sid);
        ENTRIES.push({
          submissionId: sid,
          frontendId: '',
          title: item.title || '',
          titleSlug: item.titleSlug || '',
          difficulty: '',
          isRecentExtra: true,
        });
      }
    }
  } catch (err) {
    console.warn('[LeetCode Export] Could not fetch recentAcSubmissionList:', err);
  }

  progressEl.max = ENTRIES.length;

  const SUBMISSION_QUERY = `
    query submissionDetails($submissionId: Int!) {
      submissionDetails(submissionId: $submissionId) {
        code
        timestamp
        statusCode
        runtime
        memory
        lang {
          name
          verboseName
        }
        question {
          questionId
          questionFrontendId
          title
          titleSlug
          difficulty
        }
      }
    }
  `;

  const results = [];
  const failures = [];
  let completed = 0;

  const CONCURRENCY = 3;
  let cursor = 0;

  async function worker() {
    while (cursor < ENTRIES.length) {
      const idx = cursor++;
      const entry = ENTRIES[idx];
      try {
        const resp = await graphqlRequest('submissionDetails', SUBMISSION_QUERY, {
          submissionId: Number(entry.submissionId),
        });
        const details = resp?.data?.submissionDetails;
        if (details && details.code) {
          const q = details.question || {};
          const frontId = String(q.questionFrontendId || entry.frontendId || '');
          // Skip recent extra if that problem is already covered by README entries
          if (entry.isRecentExtra && frontId && seenFrontIds.has(frontId)) {
            // Already have the user's linked README submission for this question
          } else {
            if (frontId) seenFrontIds.add(frontId);
            results.push({
              submissionId: Number(entry.submissionId),
              code: details.code,
              timestamp: details.timestamp,
              statusCode: details.statusCode,
              runtime: details.runtime,
              memory: details.memory,
              lang: details.lang,
              question: {
                questionId: q.questionId || '',
                questionFrontendId: frontId,
                title: q.title || entry.title || '',
                titleSlug: q.titleSlug || entry.titleSlug || '',
                difficulty: q.difficulty || entry.difficulty || 'Easy',
              },
            });
          }
        } else {
          failures.push({ submissionId: entry.submissionId, title: entry.title, error: resp?.errors || 'No code returned' });
        }
      } catch (err) {
        failures.push({ submissionId: entry.submissionId, title: entry.title, error: String(err) });
      } finally {
        completed++;
        progressEl.value = completed;
        statusEl.textContent = `[${completed}/${ENTRIES.length}] ${entry.frontendId ? entry.frontendId + '. ' : ''}${entry.title}`;
        await new Promise((r) => setTimeout(r, 150));
      }
    }
  }

  await Promise.all(Array.from({ length: CONCURRENCY }, () => worker()));

  const payload = {
    exportedAt: new Date().toISOString(),
    username: userStatus.username,
    totalExported: results.length,
    totalFailed: failures.length,
    submissions: results,
    failures,
  };

  const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'leetcode_export.json';
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 5000);

  titleEl.textContent = 'Export Complete!';
  statusEl.style.color = '#a6e3a1';
  statusEl.textContent = `Downloaded leetcode_export.json (${results.length} solutions${failures.length ? `, ${failures.length} failed` : ''}). Run: python scripts/import_solutions.py`;
  console.log('[LeetCode Export] Finished:', payload);
})();
