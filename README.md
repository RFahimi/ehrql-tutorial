# OpenSAFELY: Introduction to ehrQL

## Overview

This repository documents my self-directed, guided practical training using the official OpenSAFELY Introduction to ehrQL tutorial, with a focus on electronic health records (EHR) and diabetes-related Quality and Outcomes Framework (QOF) indicators.

## Learning activities

- Explored patient-level and event-level EHR data structures.
- Defined study populations using demographic, registration and clinical eligibility criteria.
- Applied SNOMED CT diagnostic codelists and dm+d medication codes.
- Implemented date-based filtering, clinical event extraction and missing-data handling.
- Constructed a patient-level dataset using ehrQL.
- Worked through simplified diabetes QOF indicators: DM006, DM014 and DM020.
- Completed and successfully executed all 11 guided tutorial quiz exercises.

## Reproducing the dataset

Run the following command in the OpenSAFELY development environment:

`opensafely exec ehrql:v1 generate-dataset dataset_definition.py --dummy-tables dummy_tables`

## Data and limitations

This repository uses fictional patient records provided by the official tutorial. No real NHS patient data were accessed or analysed. The code is intended for educational purposes and does not constitute a validated implementation of NHS QOF indicators.

## Acknowledgements

Based on the official OpenSAFELY Introduction to ehrQL tutorial, developed by the Bennett Institute for Applied Data Science.

- Tutorial: https://docs.opensafely.org/ehrql/tutorials/introduction-to-ehrql/
- Original repository: https://github.com/opensafely/ehrql-tutorial

## Author

Reza Fahimi

PhD Researcher, Warwick Medical School, University of Warwick

December 2026