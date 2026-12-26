import React,{useState} from 'react'
import {FaSearch} from "react-icons/fa";
import "./SearchBar.css";





export const SearchBar = ({setResults}) =>{
    const [input,setInput] = useState("");

    async function handleSearch(){
        if (input.trim() ===""){
            return;
        }

        const response = await fetch("http://localhost:8000/phenotypes",{
            method: "POST",
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                phenotypes: input.split(',')
            })
        })

        if (!response.ok){
            throw new Error("Request failed")
        }

        const data = await response.json();
        
        setResults(data);
        console.log(data);
    }

    function handleKeyPress(event){
        if (event.key === 'Enter'){
            handleSearch()
        }
    }

    return (
        <div className = "input-wrapper">
            <FaSearch id="search-icon"></FaSearch>
            <input placeholder = "Type to search..." value = {input}
             onChange={(e) => setInput(e.target.value)}
             onKeyDown = {handleKeyPress}></input>
        </div>
    )
}