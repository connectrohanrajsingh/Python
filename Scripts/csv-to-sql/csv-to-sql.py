""" 
Implemented by Rohan Singh (Codepotion)
This script can generate sql ready to be inserted in database by reading the values from the csv file

- Place the file within the same folder where this script resides

- Csv instruction
    - Make sure your csv file is encoded with utf8 
        - You can open the file with notepad and save it again with utf8 as encoding
    - This script will assume that the very first line of the file is the name of the columns in your database
        -  You can rename the header of the file with the column names in any case it is in your database

- Modify the values with yours before execution
- open the command panel and locate to the path
- Execute the file with command line py scriptFileName.csv
"""

import csv
import uuid
import re

# csvFileName = "colors.csv"  # name of the csv file
csvFileName = "unique-consumers.csv"  # name of the csv file
rowsInSqlStement = 100  # assign the number of rows you want to insert at a time
tableName = 'colors'  # provide the name of the table
fileUUID = str(uuid.uuid4())  # typecast to string so we can replace -
filename = f"csvtosql-{fileUUID.replace('-', '')}.sql"  # sql file name
# base command to insert sql can be modified with ignore
sqlBasic = f"INSERT INTO `{tableName}` (#COLUMNS#) VALUES #VALUES#"
concanateHeader = ''

with open(file=csvFileName, mode='r', encoding="utf8", newline='') as consumers:
    csvData = list(csv.reader(consumers))  # reading the file

sqlFile = open(file=filename, mode="a")  # sql file to be generated

for header in csvData[0]:  # reading the very first line for the header
    concanateHeader += f"`{header}`,"
concanateHeader = concanateHeader.rstrip(",")  # remove the trailing ,
# sql basic has now the header element 
sqlBasic = sqlBasic.replace("#COLUMNS#", concanateHeader)


# function to clean the input
def cleanString(value):
    # remove all extra spaces within the string
    value = re.sub(r'\s+', ' ', value)
    # remove all except letters, digits, whitespace, @ . -
    value = re.sub(r"[^a-zA-Z0-9 @\.-]", "", value)
    # remove all spaces from beginnig and end
    value = value.strip()
    return value


rowsCounter = rowsInSqlStement  # initialize the counter
megaRow = ""
for rows in csvData[1:]:  # reading the file from the second line
    rows = [cleanString(s) for s in rows]
    megaRow += f"{str(tuple(rows))},"
    rowsCounter -= 1
    if (rowsCounter == 0):
        megaRow = megaRow.rstrip(",")
        megaRow = f"{megaRow};\n"  # each line will be in the next line in file
        sqlConstructed = sqlBasic.replace("#VALUES#", megaRow)
        sqlFile.write(sqlConstructed)  # writing the constructed sql to file
        megaRow = ""  # make the megaRow empty
        rowsCounter = rowsInSqlStement  # reinitialize the counter
if (megaRow):  # if there is more data left
    megaRow = megaRow.rstrip(",")
    megaRow = f"{megaRow};\n"
    sqlConstructed = sqlBasic.replace("#VALUES#", megaRow)
    sqlFile.write(sqlConstructed)
    megaRow = ""

sqlFile.close()
print(f"SQL file generated - `{filename}` ")
