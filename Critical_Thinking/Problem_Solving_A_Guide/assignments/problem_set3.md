**Homework, Day 3:**
- What assumption did you make this week, in your research or clinical work, **about the data you were working with**? Was it justified?
-------

- **Mini-Case Study, Day 3:** Hospital considering adoption of an Ai diagnostic system (introduced in class). 
    - The company has given Riverbend a **Technical Dossier** that give the following information (also found in the Module_3_Dec2026 pdf).Below are the relevant excerpts.
    - Apply **PPDAC** (details given below, after the technical dossier infor) to evaluate the system's technical dossier. This includes training data, target population, performance metrics, confounding, external validity, and proposed clinical use. Revise the recommendation and confidence assessment and comments to the recommendation table.

**A. Development data and labels.**

      - 50,000 chest radiographs from about 31,000 patients at three urban academic medical centers (2015–2020). About 60% were inpatient films and 40% ED films.
      - Images were randomly split into training (70%), validation (10%), and test (20%) sets at the image level.
      - Label: an image is “pneumonia-positive” if its radiology report contained pneumonia-related terms, identified by automated text search. No culture results, chart review, or clinical follow-up were used.
      - The test set has 10,000 images. Pneumonia prevalence in the test set is 21.9%.
      - All images came from scanners made by two manufacturers. Riverbend’s detectors are from a third.

 **B. Who the patients were compared to Riverbed**:
 |Characteristic|Vendor Development Data| Riverbend ED (estimated)|
 |:---:|:----:|:-----:|
 |Median Age| 52|61
 |Aged 75 or older |11%|24%|
 |Setting| 60% inpatient; 40% ED| 100%ED|
 |Pneumonia Prevalence among chest films| 21.9%|about 8%|
 |Portable (bedside films)| 30%|about 12%|
 |Performance reported by age, sex, race, or comorbidity | None| n/a|
 
**C.Performance on the test set. Headline: AUC 0.95, sensitivity 93%, specificity 87%. The same test set, split by how the film was taken:** 
|Film Type|Films| Pneumonia|Prevalence|Detected| Missed| Sensitivity| False Alarms| Specificity|
|:---:|:----:|:-----:|:----:|:-----:|:----:|:----:|:----:|:----:|
|Portable|3,000|1,35045%|1323|27|98%|495 of 1,650|70%|
|Fixed-room|7,000|840|12%|714|126|85%|493 of 6,160|92%|
|All|10,000|2,190| 21.9%|2,037|153|93%|988 of 7,810|87%|

**D. Regulatory and outcome evidence.**
- The FDA clearance covers “notification and prioritization of suspected pneumonia on chest radiographs.” The indication states the device is not intended to rule out disease or to replace clinical interpretation.
- No prospective study and no measurement of patient outcomes (time to antibiotics, admissions, deaths) are reported. All evidence is diagnostic accuracy on retrospective data.

**Take any TWO of the following six topic and for each one name the PPDAC stage where the issue arises, the problem you see, and the question you would ask the vendor**
|Topic| PPDAC stage | Prompts|
|:----:|:----:|:----:|
|Training data & labels| Data| How was truth defined? What is the best the model could do if the labels are expert opinion?|
|Target Population | Problem, Plan| Who is in the data, and who is Riverbend's patient? What is missing?|
|Performance metrics|Analysis|What do AUC, sensitivity and specificity hide? What other information could a hospital want?|
|Confounding|Analysis| What else travels with portable film and with pneumonia? What might the model be using?|
|External Validity|Conclusions|Which differences (age, setting, prevalence, scanner) matter the most and why?|
|Proposed clinical use|Problem, Conclusion| Does the evidence match the use case? Is the proposed use the cleared us?|

----------------
Here is the original table (that you are adding to each module). 
|Checkpoint| Option (A-D)| Confidence (0-100%)|Strongest (Day 1)/weakest (Day 2) reasons | What would change my mind?| Biggest unknown| 
|:----:|:----:|:----:|:----:|:----:|:-----:|
|Day 1||||||
|Day 2||||||
|**Day 3**||||||
|Day 4||||||

--------
- **Personal Heuristic Protocol, Day 3**: For the Personal Heuristic Protocol, include (if it makes sense to do so) the following in your discussions: 
1.	Kahneman: What system 1 trap was in your reasoning? 
2.	Paul-Elder: What was the weakest element in your reasoning? 
3.	Poly: Which step failed (or was weakest)? 
4.	PPDAC: Where did your pipelines break? 
