from Models.users import User


class UserFactory:

    @staticmethod
    def create_from_row(row):

        return User(
            nif=row["nif"],
            name=row["name"],
            date_birth=row["date_birth"],
            address=row["address"],
            email=row["email"],
            phone=row["phone"],
            rol=row["rol"],
            id=row["id"]
        )