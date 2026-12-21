
# Example Python Code to Insert a Document

from pymongo import MongoClient
from bson.objectid import ObjectId
from pymongo.errors import PyMongoError


class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(
        self,
        username,
        password,
        database="aac",
        collection="animals",
        host="localhost",
        port=27017,
    ):
        # Initializing the MongoClient. This helps to access the MongoDB
        # databases and collections. This is hard-wired to use the aac
        # database, the animals collection, and the aac user.
        #
        # You must edit the password below for your environment.
        #
        # Connection Variables
        #
        #
        # Initialize Connection
        #
        self.client = MongoClient(
            host=host,
            port=port,
            username=username,
            password=password,
            authSource="admin",
            serverSelectionTimeoutMS=5000,
        )

        self.database = self.client[database]
        self.collection = self.database[collection]

        # Confirm that MongoDB is reachable before running CRUD operations.
        self.client.admin.command("ping")


    # Create a method to return the next available record number for use in the create method

    # Complete this create method to implement the C in CRUD.
    def create(self, data):
        """Insert one document; return True on success and False otherwise."""
        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data.copy())
            return result.acknowledged
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Create operation failed: {error}")
            return False


    # Create method to implement the R in CRUD.
    def read(self, query):
        """Find matching documents and return them as a list, or [] on failure."""
        if not isinstance(query, dict):
            return []

        try:
            # find() returns a cursor, which is converted to the required list.
            return list(self.collection.find(query))
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Read operation failed: {error}")
            return []


    # Complete this update method to implement the U in CRUD.
    def update(self, query, update_data):
        """Update matching documents and return the number modified."""
        if (
            not isinstance(query, dict) or not query
            or not isinstance(update_data, dict) or not update_data
        ):
            return 0

        try:
            # Use MongoDB update operators, for example {"$set": {"name": "New"}}.
            result = self.collection.update_many(query, update_data)
            return result.modified_count
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Update operation failed: {error}")
            return 0


    # Complete this delete method to implement the D in CRUD.
    def delete(self, query):
        """Delete matching documents and return the number removed."""
        if not isinstance(query, dict) or not query:
            return 0

        try:
            # Require a nonempty query to avoid deleting the entire collection.
            result = self.collection.delete_many(query)
            return result.deleted_count
        except (PyMongoError, TypeError, ValueError) as error:
            print(f"Delete operation failed: {error}")
            return 0
