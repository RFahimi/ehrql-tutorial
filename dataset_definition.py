from ehrql import codelist_from_csv, create_dataset, days, show
from ehrql.tables.core import patients, practice_registrations, clinical_events, medications

index_date = "2024-03-31"

diabetes_codes = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-dm_cod.csv",
    column="code"
)

resolved_codes = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-dmres_cod.csv",
    column="code"
)

age = patients.age_on(index_date)
eligible_age = age >= 17
alive = patients.is_alive_on(index_date)

registered = (
    practice_registrations
    .where(practice_registrations.start_date <= index_date)
    .except_where(practice_registrations.end_date < index_date)
    .exists_for_patient()
)

def latest_event_date(codes):
    events = clinical_events.where(
        clinical_events.snomedct_code.is_in(codes)
    ).where(clinical_events.date <= index_date)

    return events.sort_by(
        clinical_events.date
    ).last_for_patient().date

last_diagnosis = latest_event_date(diabetes_codes)
last_resolved = latest_event_date(resolved_codes)

unresolved_diabetes = last_diagnosis.is_not_null() & (
    last_resolved.is_null() | (last_resolved < last_diagnosis)
)

on_register = (
    eligible_age & alive & registered & unresolved_diabetes
)

proteinuria_codes = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-prt_cod.csv",
    column="code"
)

microalbuminuria_codes = codelist_from_csv(
    "codelists/nhsd-primary-care-domain-refsets-mal_cod.csv",
    column="code"
)

ace_codes = codelist_from_csv(
    "codelists/opensafely-ace-inhibitor-medications.csv",
    column="code"
)

arb_codes = codelist_from_csv(
    "codelists/opensafely-angiotensin-ii-receptor-blockers-arbs.csv",
    column="code"
)

prior_events = clinical_events.where(
    clinical_events.date <= index_date
)

recent_medications = medications.where(
    medications.date.is_on_or_between(
        index_date - days(180), index_date
    )
)

has_proteinuria = prior_events.where(
    clinical_events.snomedct_code.is_in(proteinuria_codes)
).exists_for_patient()

has_microalbuminuria = prior_events.where(
    clinical_events.snomedct_code.is_in(microalbuminuria_codes)
).exists_for_patient()

has_ace = recent_medications.where(
    medications.dmd_code.is_in(ace_codes)
).exists_for_patient()

has_arb = recent_medications.where(
    medications.dmd_code.is_in(arb_codes)
).exists_for_patient()

dataset = create_dataset()
dataset.define_population(on_register)

dataset.age = age
dataset.sex = patients.sex
dataset.prt_or_mal = has_proteinuria | has_microalbuminuria
dataset.ace_or_arb = has_ace | has_arb

show(dataset)