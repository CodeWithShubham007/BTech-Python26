// let arr = [1, 2, 3, 4, 5, 6, 7]
let arr = [
    {name: "Abc", age: 23},
    {name: "Abc", age: 23},
    {name: "Abc", age: 23},
    {name: "Abc", age: 23},
    {name: "Abc", age: 23},
    {name: "Abc", age: 23},
    {name: "Abc", age: 23},
]

// for(let i  = 0 ; i < arr.length; i++){
//     console.log(arr[i]);
// }

// map method
arr.map((data, index) => {
    console.log(index, data);
    
})