import pandas as pd

user_data = pd.read_csv('user_data.csv')
orphan_data = pd.read_csv('orphan_data.csv')

# توحيد اسماء الاعمده في الداتا سيت
user_data.columns = [col.strip().lower().replace(" ", "_") for col in user_data.columns]
orphan_data.columns = [col.strip().lower().replace(" ", "_") for col in orphan_data.columns]


def clean_gender(col):
    col = col.str.strip().str.lower()
    col = col.replace({
        'f': 'female',
        'female': 'female',
        'm': 'male',
        'male': 'male'
    })
    col = col.where(col.isin(['female', 'male']), 'unknown')
    return col

# Clean orphan_data
if 'age' in orphan_data.columns:                            # if type = char => NaN => 0
    orphan_data['age'] = pd.to_numeric(orphan_data['age'], errors='coerce').fillna(0).astype(int)

if 'gender' in orphan_data.columns:
    orphan_data['gender'] = clean_gender(orphan_data['gender'])
else:
    print("Column 'gender' is missing in orphan_data!")

if 'admission_date' in orphan_data.columns:
    orphan_data['admission_date'] = pd.to_datetime(orphan_data['admission_date'], errors='coerce')
    most_common_date = orphan_data['admission_date'].mode().iloc[0] #هاخد اول قيمه رجعت ليا
    orphan_data['admission_date'] = orphan_data['admission_date'].fillna(most_common_date)

if 'health_status' in orphan_data.columns:
    orphan_data['health_status'] = orphan_data['health_status'].fillna('healthy').str.lower()

# Clean user_data
for col in ['email', 'password']:
    if col in user_data.columns:
        user_data[col] = user_data[col].fillna('unknown')

if 'gender' in user_data.columns:
    user_data['gender'] = clean_gender(user_data['gender'])

for date_col in ['birthdate', 'registration_date']:
    if date_col in user_data.columns:
        user_data[date_col] = pd.to_datetime(user_data[date_col], errors='coerce')

# integration datasets based on sponsor_id matching user_id
merged_data = pd.merge(
    orphan_data, 
    user_data, 
    how='left', 
    left_on='sponsor_id', 
    right_on='user_id', 
    suffixes=('_orphan', '_user')
)

merged_data.to_csv('integrated_data.csv', index=False)
print("Integration successful. File saved as: integrated_data.csv")
