MUNICIPALITY_NAME = "Allen, Northern Samar"

GRAPH = {
    "Allen Municipal Hall (Kinabranan I)": {
        "St. James the Greater Parish Church": 180,
        "Allen Public Market": 220,
        "Sabang Boulevard": 350,
    },
    "St. James the Greater Parish Church": {
        "Allen Municipal Hall (Kinabranan I)": 180,
        "Allen Town Plaza": 120,
        "Kinabranan II Junction": 260,
    },
    "Allen Town Plaza": {
        "St. James the Greater Parish Church": 120,
        "Allen Public Market": 150,
        "Florentino Das Memorial": 240,
    },
    "Allen Public Market": {
        "Allen Municipal Hall (Kinabranan I)": 220,
        "Allen Town Plaza": 150,
        "Sabang Zone I Terminal": 300,
    },
    "Florentino Das Memorial": {
        "Allen Town Plaza": 240,
        "Sabang Boulevard": 200,
    },
    "Sabang Boulevard": {
        "Allen Municipal Hall (Kinabranan I)": 350,
        "Florentino Das Memorial": 200,
        "Sabang Zone I Terminal": 280,
        "Sabang Zone II Coastal Road": 450,
    },
    "Sabang Zone I Terminal": {
        "Allen Public Market": 300,
        "Sabang Boulevard": 280,
        "Jubasan Port": 950,
    },
    "Sabang Zone II Coastal Road": {
        "Sabang Boulevard": 450,
        "Jubasan Port": 700,
        "Barangay Lo-oc Junction": 1300,
    },
    "Kinabranan II Junction": {
        "St. James the Greater Parish Church": 260,
        "Allen District Hospital": 650,
        "Barangay Lipata Junction": 1100,
    },
    "Allen District Hospital": {
        "Kinabranan II Junction": 650,
        "Barangay Lipata Junction": 600,
        "Barangay Lagundi Highway": 1400,
    },
    "Barangay Lipata Junction": {
        "Kinabranan II Junction": 1100,
        "Allen District Hospital": 600,
        "Dapdap RoRo Port": 850,
        "Barangay Lo-oc Junction": 900,
    },
    "Dapdap RoRo Port": {
        "Barangay Lipata Junction": 850,
        "Barangay Lo-oc Junction": 750,
    },
    "Barangay Lo-oc Junction": {
        "Sabang Zone II Coastal Road": 1300,
        "Barangay Lipata Junction": 900,
        "Dapdap RoRo Port": 750,
        "Lo-oc Ferry Terminal": 500,
    },
    "Lo-oc Ferry Terminal": {
        "Barangay Lo-oc Junction": 500,
    },
    "Jubasan Port": {
        "Sabang Zone I Terminal": 950,
        "Sabang Zone II Coastal Road": 700,
        "Barangay Cabacungan": 1800,
    },
    "Barangay Cabacungan": {
        "Jubasan Port": 1800,
    },
    "Barangay Lagundi Highway": {
        "Allen District Hospital": 1400,
        "Barangay Victoria Boundary": 2200,
    },
    "Barangay Victoria Boundary": {
        "Barangay Lagundi Highway": 2200,
    },
    "Capul Island Ferry Terminal": {},
}