//! PyO3-модуль `fastops`: функция `sum_squares_py` (лаб. п.6–8).
use pyo3::prelude::*;

#[pyfunction]
fn sum_squares_py(numbers: Vec<i64>) -> i64 {
    numbers.iter().map(|x| x * x).sum()
}

#[pymodule]
fn fastops(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(sum_squares_py, m)?)?;
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn sum_matches() {
        let v: Vec<i64> = vec![1, 2, 3, 4, 5];
        let s: i64 = v.iter().map(|x| x * x).sum();
        assert_eq!(s, 55);
    }
}
