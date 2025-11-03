# patient_management.py

def search_by_disease(patients, disease):
    """Return list of patient names matching the given disease."""
    result = [p["Name"] for p in patients if p["Disease"].lower() == disease.lower()]
    return result if result else ["No patients found."]


# Example
if __name__ == "__main__":
    patients = [
        {"Name": "Alice", "Age": 30, "Disease": "Flu"},
        {"Name": "Bob", "Age": 45, "Disease": "Diabetes"},
        {"Name": "Charlie", "Age": 35, "Disease": "Flu"}
    ]
    search_disease = "Flu"
    print(f"Patients with {search_disease}: {search_by_disease(patients, search_disease)}")
