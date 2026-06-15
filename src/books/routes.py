from fastapi import APIRouter,status,Depends
from sqlmodel.ext.asyncio.session import AsyncSession
from pydantic import BaseModel
from src.books.schemas import Book,BookUpdateModel,BookCreateModel
# from src.books.book_data import books
from typing import List
from fastapi.exceptions import HTTPException
from src.db.main import get_session
from src.books.service import BookService
from src.auth.dependencies import AccessTokenBearer


book_router =APIRouter()
access_token_bearer =AccessTokenBearer()
book_service=BookService()

# control +shift + L is going to select everyword you select

@book_router.get('/',response_model=List[Book])
async def get_all_books(session:AsyncSession=Depends(get_session),token_details=Depends(access_token_bearer)):
    print(token_details)
    books=await book_service.get_all_books(session)
    return books


@book_router.post("/",status_code=status.HTTP_201_CREATED,response_model=Book)
async def create_a_book(book_data:BookCreateModel,session:AsyncSession=Depends(get_session),token_details=Depends(access_token_bearer)) ->dict:
    # new_book =book_data.model_dump()
    # books.append(new_book)
    new_book =await book_service.create_book(book_data,session)
    return new_book


@book_router.get('/{book_uid}',response_model=Book)
async def get_book(book_uid:str,session:AsyncSession =Depends(get_session)) ->dict:
    # for book in books:
    #     if book['id']==book_id:
    #         return book

    book =await book_service.get_book(book_uid,session)

    if book:
        return book
    
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="BOOK not found"
                        )

@book_router.patch('/{book_uid}',response_model=Book)
async def update_book(book_uid:str,book_update_data:BookUpdateModel,session:AsyncSession =Depends(get_session),token_details=Depends(access_token_bearer)) ->dict:
    
    # for book in books:
    #     if book['id'] ==book_id:
    #         book['title']=book_update_data.title
    #         book['publisher']=book_update_data.publisher
    #         book['page_count']=book_update_data.page_count
    #         book['language']=book_update_data.language
    updated_book=await book_service.update_book(book_uid, book_update_data,session)
            # return book
    if update_book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="BOOk not found")

    else:
        return updated_book
    


@book_router.delete('/{book_uid}',status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_uid:str,session:AsyncSession =Depends(get_session),token_details=Depends(access_token_bearer)):
    # for book in books:
    #     if book['id']==book_id:
    #         books.remove(book)

    #         return {}
    book_to_delete = await book_service.delete_book(book_uid,session)


    if book_to_delete:
        return {}
    
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="BOOk not found")