import './App.css'
import { useState } from 'react'
import { SearchBar } from './components/SearchBar'
import { SearchResultsList } from './components/SearchResultsList'

function Header({title,description}){
  return (
    <div className = "container">
      <h1>{title}</h1>
      <p>{description}</p>
    </div>
  )
}

function MainPage(){
  const appName = "Rare Disease Phenotype Explorer"
  const desc = "Input disease characteristics to find possible diseases"
  const [results,setResults] = useState([])

  return <div className = "MainPage">
      <Header title = {appName} description = {desc}></Header>
      <SearchBar setResults = {setResults}></SearchBar>
      <SearchResultsList results = {results}></SearchResultsList>
  </div>
}

export default MainPage;