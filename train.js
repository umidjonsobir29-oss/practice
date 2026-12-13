function getReverse(str) {
    let result = "";
    for (let i = result.length - 1; i >= 0; i--) {
        result += str[i];
    };
    return result;
};
const natija = getReverse("hello");
console.log(natija);