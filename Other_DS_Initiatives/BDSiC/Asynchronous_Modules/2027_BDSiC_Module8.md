# BDSiC Asynchronous Module 8: Data Science Readiness
---
## Module Overview
### How to Complete this Module

Completion of this module is due by 11:59pm on Friday, January 8, 2027. 

You can create your own notebook or use the project template as a starting point.

Saving the notebook in your shared Google Drive folder is sufficient for submission.

### AI Use Policy

As with everything in this course, we recommend attempting the activities without the help of an LLM. The foundational understanding you build in this asynchronous curriculum will support you in successfully completing your course project. Using an LLM may impact your understanding of the material, which may influence your ability to apply these ideas to your project.

---

## 1. Data Science Readiness

Perform an analysis of one of the provided datasets utilizing Python. Your analysis should include:
* Import and inspection of the dataset
    * Utilize Pandas to import a dataset and identify key properties like size and shape.
*	Simple manipulation
    * Subset or group the dataset by a variable of interest.
*	One short coding decision
    * Incorporate at least one loop, boolean expression, or conditional statement. For example, a boolean statement used to filter data.
* Summary statistics
    * Calculate summary statistics for at least two variables. 
* One visualization of your choice
    * Create at least one graph. In a text cell, explain your choice of variable(s) and graph type.
*	One hypothesis
    * Identify a hypothesis test you could use to evaluate a variable in your DataFrame. Provide the null hypothesis.
*	One interpretation
    * Explain what a significant p-value would mean (and importantly, what it doesn’t mean) in context.
    * Note that you do not have to actually calculate a p-value.
*	One error resolution
    * While coding, document at least one error that you encountered and explain how you addressed it. If you do not run into any coding errors, explain one common error that you could have made.

All of the code and results should be contained in one Jupyter notebook and should meet the following requirements:
* The notebook should run without errors
* All code blocks should contain clear, concise comments
* Include justifications for key coding and scientific decisions
* Text in markdown cells should be formatted cleanly to make it easy to identify sections of analysis
* At least one of the coding steps listed above should be outlined in pseudocode in a text block directly before the relevant coding block

## 1a. Datasets
Please use one of the following datasets for your analysis:
1. [Simulated Mouse Study](https://raw.githubusercontent.com/DAP2022/DataScienceTrainingCurriculum/refs/heads/main/Other_DS_Initiatives/BDSiC/Datasets/mouse_study_clean.csv)  
    * 160 adult mice from two hypothetical strains
    * Each animal was assigned to Control or Drug X in the simulation
    * Batch is the day-7 assay batch
        * 20 animals from each strain per treatment, per assay batch.
    * Measures:
        * Baseline body weight precedes treatment;
        * a normalized log₂ gene-expression measure is recorded on day 7;
        * response is a binary day-28 endpoint.
    
    One row represents one mouse.

    | Variable | Meaning |
    | --- | --- |
    | Mouse_ID | Unique animal identifier |
    | Mouse_Strain | Strain A or B |
    | Treatment_Group | Control or Drug X |
    | Batch | Assay batch |
    | Body_Weight_g | Baseline weight, grams |
    | Gene_Expression | Day-7 normalized log₂ expression |
    | Assay_status | Passed or Failed (day-7 assay) |
    | Response_Day28 | Responder or Non-responder |

2. [Malaria Maize](https://raw.githubusercontent.com/DAP2022/DataScienceTrainingCurriculum/refs/heads/main/Other_DS_Initiatives/BDSiC/Asynchronous_Modules/Data/malariaMaize.csv)  
Source: [Yeshiwondim, McCann, Kiszewski, & Ye-Ebiyo. (2005).](https://www.researchgate.net/publication/7544280_New_evidence_of_the_effects_of_agro-ecologic_change_on_malaria_transmission)

    One row representes one village.
    | Variable | Meaning |
    | --- | --- |
    | Village | Name of village in the Bure District of northwestern Ethiopia | 
    | Maize_yield | Yield of cultivated maize (high, medium, low) |
    | Mean\_elevation\_m | Mean village elevation in meters |
    | Person_years | Person-years is measurement unit that combines the number of people in a study with the amount of time each person is observed (3 years in this case) | 
    | Malaria_cases | Number of malaria cases observed over 3 years (1997-1999) |
    | Incidence_Rate | Malaria incidence per 10,000 person-years| 

3.  [Dataset adapted from the Minority Health County Index](https://github.com/DAP2022/DataScienceTrainingCurriculum/raw/refs/heads/main/Other_DS_Initiatives/BDSiC/Asynchronous_Modules/Data/MHI_2022_US_county_modified.csv)  
Original Source: [Office of Minority Health](https://minorityhealth.hhs.gov/minority-health-index)

    One row represents one US county.
    | Variable or Abbreviation | Description | Measure |
    | --- | --- | --- |
    | STATE | State name | Geography |
    | ST_ABBR | State abbreviation | Geography |
    | COUNTY | County name | Geography |
    | E_TOTPOP | Total Population | Estimate |
    | E_HU | Housing units | Estimate | 
    | E_HH | Households | Estimate | 
    | EP_POV150 | Persons below 150% of federal poverty line | Percentage Estimate | 
    | EP_UNEMP | Civilian age 16+ unemployed | Percentage Estimate | 
    | EP_HBURD | Housing cost-burdened occupied housing units with annual income less than $75,000 (30%+ of income spent on housing costs) | Percentage Estimate | 
    | EP_NOHSDP | Persons age 25+ with no high school diploma | Percentage Estimate | 
    | EP_UNINSUR | Persons without health insurance | Percentage Estimate | 
    | EP_AGE65 | Persons age 65 and older | Percentage Estimate | 
    | EP_AGE17 | Persons age 17 and younger | Percentage Estimate | 
    | EP_DISABL | Civilian noninstitutionalized population with a disability | Percentage Estimate |
    | EP_SNGPNT | Single parent household with children under 18 | Percentage Estimate | 
    | EP_AIAN | American Indian and Alaska Native, not Hispanic or Latino | Percentage Estimate | 
    | EP_ASIAN | Asian, not Hispanic or Latino | Percentage Estimate | 
    | EP_AFAM | African American or Black, not Hispanic or Latino | Percentage Estimate | 
    | EP_NHPI | Native Hawaiian/Pacific Islander, not Hispanic or Latino | Percentage Estimate | 
    | EP_HISP | Hispanic or Latino/a | Percentage Estimate | 
    | EP_TWOMORE | Two or more races, not Hispanic or Latino | Percentage Estimate | 
    | EP_OTHERRACE | Some Other Race Alone, not Hispanic or Latino | Percentage Estimate | 
    | EP_MUNIT | Housing in structures with 10 or more units | Percentage Estimate | 
    | EP_MOBILE | Mobile homes | Percentage Estimate | 
    | EP_CROWD | At household level (occupied housing units), more people than rooms | Percentage Estimate | 
    | EP_NOVEH | Households with no vehicle available | Percentage Estimate | 
    | EP_GROUPQ | Persons in group quarters | Percentage Estimate | 
    | R_HOSP | Hospitals per 100,000 | Rate | 
    | R_PCP | Primary care physicians | Rate | 
    | R_CARDIO | Total Cardiovascular Disease Death Rate per 100,000 | Rate | 
    | ER_DIAB | Diagnosed Diabetes; Total per 100,000; Adults Aged 20+ Years | Estimated Rate | 
    | EP_NOINT | Households with no Internet access | Percentage Estimate | 

