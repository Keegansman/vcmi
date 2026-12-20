dic = {
    "applicationIdSuffix": ".sync",
    "applicationLabel": "VCMI Sync",
    "applicationVariant": "sync",
    "signingConfig": "dailySigning",
}
print(";".join([f"{key}={value}" for key, value in dic.items()]))
