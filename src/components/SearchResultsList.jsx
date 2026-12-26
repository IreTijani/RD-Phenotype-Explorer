import React,{useState} from 'react'
import "./SearchResultsList.css"

export const SearchResultsList = ({results}) =>{
    return <div className = "search-results">
    {
        results.map((result,id) =>{
            return <div key = {id}>{result.name}</div>
        })
    }
    </div>
}