# Midterm preparation — Fall 2026–2027

## Confirmed format

From the [instructor's Teams announcement](../resources/2026-2027-fall/midterm-announcement.md):
**7 multiple-choice questions, 40 minutes**. Bring your own calculator; sharing it
is forbidden. An interest factor table and Turkish equivalents of some economic
terms will be provided. No extra paper will be provided. Practise compact workings.
The announcement does not specify the date, exact topic distribution, calculator
model restrictions, or permission to bring your own notes.

## Start from zero: the study path

The [cash-flow lecture notes](../resources/2026-2027-fall/lecture-cash-flow-notes.md)
identify the instructor's repeated emphasis: read the factor table, place payments
correctly, and translate a computer-engineering scenario into signed cash flows.
Use this order; you do not need to finish the trading or agent lessons first.
The sequence is a study recommendation, not a guaranteed question distribution.

1. **Cash-flow language and timeline.** Learn P (single present amount), F (single
   future amount), A (equal amount each period), i and n. Draw receipts positive,
   disbursements negative. Mark the requested target date. W6 pp. 3–17;
   recording 00:26–02:56 and 23:25–25:00.
2. **Read all six table columns.** Wanted/given → rate → n row → factor → multiply.
   Practise F/P, P/F, F/A, A/F, P/A and A/P. Derivation memorization is not the
   instructor's focus. W6 pp. 18–36; recording 03:54–13:30. A factor table is
   promised, **not a separate formula sheet** (17:04).
3. **Timing and shifted payments.** Count arrows, not just the last year number.
   P/A lies one period before the first A; F/A lies at the last A. Practise year
   beginning versus year end, and a first repayment at the end of year 2.
   W6 pp. 37–51; recording 14:10–16:12 and 19:27–20:35.
4. **Uneven/composite flows.** Move all flows to one date, preserving signs. At an
   intermediate target such as t=4, compound earlier flows and discount later
   ones. For an unknown A, combine known amounts at one date before choosing A/F
   or A/P. W6 pp. 53–69; recording 17:29–18:27 and 21:10–24:25.
5. **Software-company decisions.** Turn cloud/API/LLM costs and revenues into a
   timeline. Compare alternatives over the same horizon and at the same rate;
   for equal service/benefits choose the lower equivalent cost. Recording
   24:25–25:00 and 27:38–29:06. Review W5 costs and feasibility for the scenario.
6. **Timed practice.** Solve seven multiple-choice questions in 40 minutes; review
   wrong factor, wrong date and wrong sign separately.

[Open the beginner cash-flow path](https://akdenizos.org/lab/cse-481/cash-flow-path.html).
Each step has a worked example and a self-check before the timed mock.

## Supporting topics and scope limits

- **W5:** [analysis slides](../resources/2026-2027-fall/week-05-engineering-economics-analysis.pdf)
  and [computer-engineering examples](../resources/2026-2027-fall/week-05-engineering-economics-computer-engineers.pdf):
  feasibility, life cycle, fixed/variable, recurring/non-recurring, sunk/opportunity
  costs, simple/compound interest and simple payback. These support interpreting
  scenarios; simple payback is not discounted capital recovery.
- **Arithmetic/geometric gradients:** at 25:00–26:49 the lecturer places them in a
  possible later lesson, possibly after the midterm. Lower priority unless a
  subsequent class confirms them. This is not a definitive exclusion.
- **W1–W3 trading, indicators and harness/brief §38:** supplementary revision.
  This excerpt does not single them out as the exam's focus, and does not rule
  them out. “LLM company” in a scenario does not mean an architecture question.
- Detailed NPV/IRR/MIRR and other book extensions are not established as midterm
  topics by this excerpt. Comparing present equivalent values remains central.

## Which exam instructions apply?

The recording's 26:49–28:22 discussion mentions roughly 30 minutes and around
three mathematical problems alongside test questions. Use the later Teams notice
for the final format: **7 multiple-choice questions / 40 minutes**. There is no
confirmed quota of three calculation questions. The lecture supplies study focus;
the notice supplies the exam rules.

## Interest table: choose the column before calculating

Notation is **wanted / given**. With rate `i` per period and `n` periods:

| Want, given | Table factor | Calculation |
|---|---|---|
| F, P | F/P | F = P(1+i)^n |
| P, F | P/F | P = F/(1+i)^n |
| F, equal A | F/A | F = A[(1+i)^n−1]/i |
| A, F | A/F · sinking fund | A = Fi/[(1+i)^n−1] |
| P, equal A | P/A | P = A[1−(1+i)^−n]/i |
| A, P | A/P · capital recovery | A = Pi/[1−(1+i)^−n] |

These series factors assume payments at `t=1,…,n`. P lies **one period before the
first A**, F at the last A. For an annuity due with the same payment count, move
each payment one period earlier; value at a fixed comparison date is multiplied
by `(1+i)`. A deferred series must be discounted again to `t=0`.
Match rate and payment periods. At `i=0`, use the limits: F=P, F=nA, P=nA,
A=F/n or P/n. For irregular flows, `PW = Σ C_t/(1+i)^t`, including `C_0`.

Examples checked independently (table rounding can change the last digits):

- W6 p. 24: 20,000(F/P,10%,5) = 32,210.20; four-decimal table ≈ 32,210.
- W6 p. 25: 30,000(P/F,8%,5) = 20,417.50; table ≈ 20,418.
- W6 p. 37: 3,000(F/A,7%,10) = 41,449.34; table ≈ 41,449.20.
- W6 p. 42: 5,000(A/F,7%,5) = 869.45; table ≈ 869.50.
- W6 p. 48: 250,000(A/P,8%,6) = 54,078.85; table ≈ 54,075.
- W6 p. 68: 25,000(P/F,10%,1) + 3,000(P/F,10%,2) +
  5,000(P/F,10%,4) = 28,621.68.

For problem interpretation, use the period stated in the question. The transcript
sometimes mixes monthly and annual wording; do not combine a yearly rate with a
monthly payment count without converting the rate.

## Compact English ↔ Turkish vocabulary

| English | Türkçe |
|---|---|
| feasibility; life cycle | yapılabilirlik/fizibilite; yaşam döngüsü |
| fixed / variable cost | sabit / değişken maliyet |
| recurring / non-recurring cost | düzenli tekrarlayan / düzenli tekrarlamayan maliyet |
| sunk / opportunity cost | batık / fırsat maliyeti |
| principal; interest rate | anapara; faiz oranı |
| present / future worth | bugünkü / gelecek değer |
| receipt / disbursement | tahsilat / ödeme |
| inflow / outflow | nakit girişi / çıkışı |
| uniform / uneven series | eşit / düzensiz seri |
| end / beginning of year | yıl sonu / yıl başı |
| sinking fund / capital recovery | birikim fonu / sermaye geri kazanımı |

Only **some** Turkish equivalents are promised in the exam; the exact list is unknown.

## Practice

[AkdenizOS Lab midterm review](https://akdenizos.org/lab/cse-481/midterm-review.html)
contains revision and a **7-question, 40-minute practice test** with a sample
factor table and explanations after submission. It is student-created practice,
not a past paper or a prediction of the exam's topic distribution. Aim for an
initial pass in 28 minutes, a second pass in 9, and 3 minutes for checking. Average
time is about 5 minutes 43 seconds per question; questions need not have equal weight.
