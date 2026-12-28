# Data dictionary

One row = one patient (20 rows). The file itself is not published. "Q" is the question number in the thesis questionnaire. All activity questions are about life **with** the prosthesis.

| Column | Meaning | Type | Allowed values |
|---|---|---|---|
| `id` | Row number, **removed** before analysis | whole number | 1 to 20 |
| `sex` | Sex (Q1) | category | Male, Female |
| `age` | Age in years (Q2) | whole number | 10 or more (younger children were excluded) |
| `residence` | Place of residence | category | Urban, Rural |
| `marital_status` | Marital status | category | Married, Single, Widowed, Divorced |
| `amputation_level` | Level of amputation (Q3) | category | Foot, Trans-tibial, Knee disarticulation, Trans-femoral |
| `prosthesis_duration` | Time using a prosthesis (Q4) | ordered category | 6 months, 1 year, More than 2 years |
| `prepared_for_prosthesis` | Felt ready to return to social life after the amputation (Q5) | ordered category | No, not at all / Yes, a little / Yes, perfectly |
| `toilet` | Uses the toilet (Q6) | category | Alone, With help |
| `washing` | Washes (Q7) | category | Alone, With help |
| `housework` | Does housework (Q8) | category | Alone, With help |
| `kitchen_equipment` | Can use kitchen equipment (Q9) | category | Yes, No |
| `meal_preparation` | Prepares meals (Q10) | category | Alone, With help |
| `dressing` | Dresses (Q11) | category | Alone, With help |
| `stairs` | Uses stairs (Q12) | category | Alone, With help |
| `indoor_movement` | Moves around inside the home (Q13) | category | Yes, No |
| `fell_with_prosthesis` | Has already had a fall (Q14) | category | Yes, No |
| `get_up_alone_after_fall` | Can get up without help (Q14, follow-up) | category | Yes, No, blank if never fell |
| `pick_up_objects` | Can pick up objects from the floor (Q15) | category | Yes, No |
| `shopping` | Does the shopping (Q16) | category | Alone, With help |
| `walk_outside` | Walks outside (Q17) | category | Without help, With help |
| `daily_walk_distance` | Distance walked per day (Q18) | ordered category | Less than 1 km, 1 to 2 km, More than 2 km |
| `walk_continuous` | How this distance is walked (Q19) | category | Continuous, With pauses |
| `walk_speed_quality_adapted` | Walking speed and quality suit the wanted tasks (Q20) | category | Yes, No |
| `drives` | Able to drive (Q21) | category | Yes, No |
| `public_transport` | Uses public transport (Q22) | category | Without help, With help, No |
| `working` | Works (Q23) | category | Yes, No |
| `work_position` | Main position at work (Q25) | category | Sitting, Standing, Both, blank if not working |
| `work_hours` | Hours of work per day (Q26) | category | Number of hours, blank if not working |
| `hobbies_before_amputation` | Had hobbies before the amputation (Q27) | category | Yes, No |
| `hobby_type` | Which hobby (Q27, follow-up) | category | Free answer, blank if no hobby |
| `hobbies_after_prosthesis` | Has hobbies since the prosthesis (Q28) | category | Yes, No |
| `travel_alone` | Can travel without a companion (Q29) | category | Yes, No |

## Not in the file

Job type (Q24) and vehicle type (Q21, follow-up) were in the questionnaire but are missing from the data file. They were left out, not reconstructed.

## Weak points in the questions

- **Q5:** the questionnaire asks if the person felt ready to return to *social life* after the amputation. The thesis figure (Figure 9) calls it preparation for the *prosthesis*, which is wrong. The column name comes from that figure; the meaning used here is the one in the questionnaire.
- **Q4:** there is no answer for a duration between 1 and 2 years.
- **Q18:** exactly 2 km fits two of the answers in the questionnaire.
