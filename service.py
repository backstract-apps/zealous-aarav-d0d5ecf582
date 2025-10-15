from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_list(db: Session):

    try:
        var = "lol"
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    try:
        mylist = ["Apple", "Banana"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    try:
        # Simple list example
        fruits = ["apple", "banana", "cherry", "orange"]
        print("List of fruits:", fruits)

        # Accessing items
        print("First fruit:", fruits[0])
        print("Last fruit:", fruits[-1])

        # Adding and removing items
        fruits.append("grape")
        print("After adding grape:", fruits)

        fruits.remove("banana")
        print("After removing banana:", fruits)

        # Looping through the list
        print("\nFruits list:")
        for fruit in fruits:
            print("I like", fruit)

        # -------------------------------------
        # List of dictionaries example
        print("\nList of dictionaries (students info):")

        students = [
            {"name": "Alice", "age": 20, "grade": "A"},
            {"name": "Bob", "age": 22, "grade": "B"},
            {"name": "Charlie", "age": 21, "grade": "A+"},
        ]

        # Display all students
        for student in students:
            print(
                f"Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}"
            )

        # Adding a new dictionary to the list
        students.append({"name": "David", "age": 23, "grade": "B+"})

        print("\nAfter adding a new student:")
        for student in students:
            print(
                f"Name: {student['name']}, Age: {student['age']}, Grade: {student['grade']}"
            )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    # Add element to the list 'mylist'
    mylist.insert(0, var)

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"var": var, "mylist": mylist},
    }
    return res
